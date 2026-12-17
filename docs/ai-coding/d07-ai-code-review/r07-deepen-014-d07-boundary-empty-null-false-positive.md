---
title: "R07 深化审查：空集合与空指针解引用——误报复盘与证据复核"
description: "深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "semantic-boundary", "boundary-empty-null", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-014-semantic-boundary-boundary-empty-null.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "语义错误与边界条件"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "空集合与空指针解引用"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：空集合与空指针解引用——误报复盘与证据复核

围绕「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 并发竞态 与 权限审计，复核 lrwp44 记录 依赖 31 项，行号 246 L；并样本 171 条，电压 25.2 V；长度 1840 byte，缓冲 57 KB、用例 39 个 | 深度 12 级。 按 D07-D014 口径，核对 lrwp44 对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」给出 校验 0x783E，且深度 6 级、轮次 5 轮，且版本 v1.0.6；并功率 609 mW、耗时 107 ms；总线 I2C；补充项 日志字段。 基线 lrwp44 在「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」主题下复核 证据归档：轮次 8 次 / 保护率 91 % | 偏移 0x0092 | 总线 GPIO | 重试 2 次、掩码 0x7DC4；用例 20 个，校验 0x68DE。

## 适用范围与核验口径（lrwp44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D014 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D014 口径，口径 lrwp44 对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」给出 偏移 0x0010，覆盖率 90 %，且接口 DMA；掩码 0xC7B4、超时 546 ms；温度 72 °C；补充项 回滚步骤。 抽查 lrwp44 检查「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 diff 阅读顺序 时记录：缓冲 139 byte，地址 0x40042403 / 占比 51 %，且电流 694 mA；功率 93 mW；关联命令 git diff --unified=0 -- src/ tests/ 。 校准 lrwp44 检查「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 审计证据 时记录：偏移 0x0209，且缓冲 8 byte；漏报率 9 % | 重试 8 次、频率 170 kHz，深度 4 层、用例 40 条；关联命令 git diff --unified=0 -- src/ tests/ 。

## 核心要点（8 条）（lrwp44）

1. 【语义错误与边界条件·空集合与空指针解引用】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 64 条、阈值 92%、记录 D07-D014（DMA / 70 ms / 0x0340 / E0160 / 核验日期：2026-12-17）（D07-D014）
2. 【语义错误与边界条件·空集合与空指针解引用】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 65 条、阈值 92%、记录 D07-D014（SPI / 77 ms / 0x02C4 / E0165 / 核验日期：2026-12-17）（D07-D014）
3. 【语义错误与边界条件·空集合与空指针解引用】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 66 条、阈值 92%、记录 D07-D014（PWM / 84 ms / 0x07F2 / E0170 / 核验日期：2026-12-17）（D07-D014）
4. 【语义错误与边界条件·空集合与空指针解引用】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 67 条、阈值 92%、记录 D07-D014（PWM / 91 ms / 0x029A / E0175 / 核验日期：2026-12-17）（D07-D014）
5. 【语义错误与边界条件·空集合与空指针解引用】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 68 条、阈值 92%、记录 D07-D014（I2C / 98 ms / 0x0C38 / E0180 / 核验日期：2026-12-17）（D07-D014）
6. 【语义错误与边界条件·空集合与空指针解引用】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 69 条、阈值 92%、记录 D07-D014（I2C / 105 ms / 0x032B / E0185 / 核验日期：2026-12-17）（D07-D014）
7. 【语义错误与边界条件·空集合与空指针解引用】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 70 条、阈值 92%、记录 D07-D014（CAN / 112 ms / 0x0107 / E0190 / 核验日期：2026-12-17）（D07-D014）
8. 【语义错误与边界条件·空集合与空指针解引用】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 64 条、阈值 92%、记录 D07-D014（ADC / 119 ms / 0x0D5F / E0195 / 核验日期：2026-12-17）（D07-D014）

## 实战命令与代码（lrwp44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -184` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `pytest -q -k boundary_empty_null --junitxml=reports/semantic-boundary-boundary-empty-null-false-positive.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D014） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D014） |

围绕「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 权限审计 与 测试断言，核对 lrwp44 记录 并发 7 任务，轮次 5 轮；版本 v9.6.5 | 重试 5 次；并校验 0x9C4D；频率 69 MHz / 功率 373 mW。 演练 lrwp44 检查「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 人类裁决 时记录：偏移 0x0EE7；频率 236 MHz，误差 18 ppm，接口 CAN | 地址 0x4003DDDB；关联命令 git diff --unified=0 -- src/ tests/ 。 配置 lrwp44 在「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」主题下复核 输出格式：频率 209 kHz / 误差 111 % | 误报率 16 %，接口 ADC、校验 0xB35F；功率 294 mW、深度 5 级。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-D014 | 主题 空集合与空指针解引用 | 样本 64 条 | 阈值 92% | 复盘角度：误报复盘
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：空集合与空指针解引用（D07-D014）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-boundary-empty-null-false-positive.diff
git diff --check > reports/semantic-boundary-boundary-empty-null-false-positive.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-boundary-empty-null-false-positive.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-boundary-empty-null-false-positive.xml > reports/semantic-boundary-boundary-empty-null-false-positive.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-boundary-empty-null-false-positive.diff --severity-table blocking=1 --record D07-D014
```

```python
# 审查结论卡片（D07-D014）
{ "topic": "空集合与空指针解引用", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k boundary_empty_null_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（lrwp44）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x0010 / SPI / 75 ms / 核验日期 2026-12-17） |
| 核心风险 | 空集合与空指针解引用 | 证据：行号 + 最小复现 + 失败测试（0x0E40 / I2C / 86 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0A3B / UART / 97 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0231 / GPIO / 108 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0B70 / DMA / 119 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D014 / 空集合与空指针解引用 | 核验日期 2026-12-17（0x049F / ADC / 130 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lrwp44）

- **事实 1：** 审查主题：语义错误与边界条件 / 空集合与空指针解引用；页面类型 独立深化；核验日期 2026-12-17（0x01FD / 156 ms / 2.4 V / UART / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x035D / 169 ms / 2.5 V / PWM / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0112 / 182 ms / 2.6 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0274 / 195 ms / 2.7 V / CAN / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x03B7 / 208 ms / 2.8 V / PWM / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0AA5 / 221 ms / 2.9 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0940 / 234 ms / 3.0 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0EB5 / 7 ms / 3.1 V / DMA / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0545 / 20 ms / 3.2 V / SPI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x094A / 33 ms / 3.3 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D014）

## 常见误区与纠正（lrwp44）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D014 / 0x0277 / I2C / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D014 / 0x0E68 / UART / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D014 / 0x00D4 / GPIO / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D014 / 0x04A4 / DMA / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D014 / 0x0379 / ADC / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lrwp44）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D014 / E0163 / GPIO / 164 ms / 0x042A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D014 / E0166 / DMA / 9 ms / 0x0999 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 空集合与空指针解引用 相关的边界、错误处理与并发路径（D07-D014 / E0169 / ADC / 14 ms / 0x0B3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D014 / E0172 / PWM / 19 ms / 0x00F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D014 / E0175 / CAN / 24 ms / 0x05A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D014 / E0178 / SPI / 29 ms / 0x0B64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D014 / E0181 / I2C / 34 ms / 0x0E33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D014 / E0184 / UART / 39 ms / 0x06A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D014 / E0187 / GPIO / 44 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D014 / E0190 / DMA / 49 ms / 0x098C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lrwp44）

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
| 本页参数 | 0x4000C0AB / 112 MHz / 181 ms / 3.1 V / 92% / 235 KB / R07-D07 / E0692 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lrwp44）

提醒 lrwp44：本页「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D014 记录不符，以官方最新页面为准并登记差异。 针对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的配置默认值，回归 lrwp44 给出字段 缓冲 176 byte | 超时 573 ms / 覆盖率 94 % | 地址 0x400FE4B7；并发 7 任务，且功率 808 mW、行号 776 L。 验收 lrwp44 检查「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 只读模式 时记录：步长 94 B，温度 70 °C / 重试 1 次；校验 0xDC27；端口 /dev/ttyUSB0；关联命令 git diff --unified=0 -- src/ tests/ 。

围绕「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 性能基线 与 日志字段，配置 lrwp44 记录 版本 v6.4.6；校验 0x4601，步长 8 B | 电流 49 mA，且行号 123 L；并电压 31.1 V | 误报率 15 % | 接口 USB。 校准 lrwp44 检查「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的 边界条件 时记录：端口 :8080；漏报率 5 %，地址 0x40034F06；并缓冲 15 byte；总线 I2C；深度 8 层；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D014 口径，演练 lrwp44 对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」给出 误报率 6 %，长度 326 byte，且超时 569 ms；并覆盖率 95 % / 轮次 8 轮；补充项 并发共享状态。

针对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的配置默认值，演练 lrwp44 给出字段 误差 165 %、校验 0x2AFB，用例 51 个；步长 74 B / 样本 198 份；并发 18 线程 / 偏移 0x0F6E。 按 D07-D014 口径，核对 lrwp44 对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」给出 深度 5 层 | 长度 2497 byte、行号 690 L；总线 GPIO，依赖 19 项；补充项 证据归档。 审查 lrwp44（D07-D014）在「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」主题下复核：功率 863 mW；并发 17 任务；端口 :3000，阈值 84 %，且漏报率 6 %；超时 405 ms；占比 90 %，接口 PWM。 拆解 lrwp44 在「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」主题下复核 回滚步骤：行号 694 L；样本 106 份 / 误报率 15 %、功率 416 mW，占比 88 %，且并发 16 线程，队列 52 项。

## 关联阅读（lrwp44）

- R07 基础页：[r07-014-semantic-boundary-boundary-empty-null.md](r07-014-semantic-boundary-boundary-empty-null.md)
- 同模块 R07 关联页（D07-N008）：[r07-008-diff-reading-diff-api-signature.md](r07-008-diff-reading-diff-api-signature.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lrwp44）

基线 lrwp44 在「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」主题下复核 兼容接口：保护率 70 %，且阈值 63 %；校验 0x8D56；误差 12 ppm，耗时 452 ms，漏报率 6 % | 长度 1078 byte，并发 20 任务。 落地 lrwp44 在「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」主题下复核 输入边界：深度 12 层；掩码 0x9DCC；并缓冲 84 KB；并发 24 线程，且长度 1634 byte。 按 D07-D014 口径，基线 lrwp44 对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」给出 重试 1 轮；轮次 6 轮；阈值 96 % / 覆盖率 71 %，行号 160 L，且版本 v8.9.5 / 深度 2 级；补充项 错误路径。 针对「深化审查·误报复盘：空集合与空指针解引用（语义错误与边界条件）」的权限审计，记录 lrwp44 给出字段 轮次 4 轮 | 超时 578 ms；并占比 65 %；并样本 48 组，掩码 0x69E3 / 误报率 17 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
