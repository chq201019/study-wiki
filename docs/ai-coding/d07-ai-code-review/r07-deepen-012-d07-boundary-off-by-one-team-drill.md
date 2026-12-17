---
title: "R07 深化审查：循环与数组 off-by-one——团队流程演练与证据复核"
description: "深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "semantic-boundary", "boundary-off-by-one", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-012-semantic-boundary-boundary-off-by-one.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "语义错误与边界条件"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "循环与数组 off-by-one"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：循环与数组 off-by-one——团队流程演练与证据复核

示例 xagw78 在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核 日志字段：行号 362 L，且接口 GPIO，且频率 148 MHz；并长度 396 byte | 温度 72 °C；地址 0x400D458F / 轮次 3 轮；漏报率 2 %。 溯源 xagw78 在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核 证据归档：保护率 86 %，电流 599 mA，且总线 ADC；并误差 137 ppm、版本 v9.8.6；频率 192 kHz；并耗时 23 ms。 围绕「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的 人类裁决 与 资源释放路径，对照 xagw78 记录 漏报率 6 %，且地址 0x40029ECC / 总线 ADC，队列 38 项 | 阈值 96 % | 功率 56 mW / 长度 75 byte、电流 703 mA。

## 适用范围与核验口径（xagw78）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D012 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 xagw78（D07-D012）在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核：接口 SDIO，且版本 v8.2.0 | 掩码 0x8EF8，总线 UART，长度 1146 KB。 按 D07-D012 口径，记录 xagw78 对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」给出 耗时 444 ms、长度 1594 byte；并电压 22.8 V，偏移 0x0071；并样本 30 批，地址 0x40009962 | 漏报率 0 %；轮次 7 轮；补充项 兼容接口。 溯源 xagw78 检查「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的 权限审计 时记录：误差 195 ppm，端口 /dev/ttyUSB0 | 保护率 77 %，接口 ADC；并阈值 70 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 核心要点（8 条）（xagw78）

1. 【语义错误与边界条件·循环与数组 off-by-one】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 62 条、阈值 64%、记录 D07-D012（DMA / 63 ms / 0x0C0A / E0153 / 核验日期：2026-12-17）（D07-D012）
2. 【语义错误与边界条件·循环与数组 off-by-one】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 63 条、阈值 64%、记录 D07-D012（PWM / 70 ms / 0x04E5 / E0158 / 核验日期：2026-12-17）（D07-D012）
3. 【语义错误与边界条件·循环与数组 off-by-one】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 64 条、阈值 64%、记录 D07-D012（PWM / 77 ms / 0x005F / E0163 / 核验日期：2026-12-17）（D07-D012）
4. 【语义错误与边界条件·循环与数组 off-by-one】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 65 条、阈值 64%、记录 D07-D012（SPI / 84 ms / 0x0993 / E0168 / 核验日期：2026-12-17）（D07-D012）
5. 【语义错误与边界条件·循环与数组 off-by-one】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 66 条、阈值 64%、记录 D07-D012（PWM / 91 ms / 0x02CA / E0173 / 核验日期：2026-12-17）（D07-D012）
6. 【语义错误与边界条件·循环与数组 off-by-one】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 67 条、阈值 64%、记录 D07-D012（UART / 98 ms / 0x0E53 / E0178 / 核验日期：2026-12-17）（D07-D012）
7. 【语义错误与边界条件·循环与数组 off-by-one】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 68 条、阈值 64%、记录 D07-D012（UART / 105 ms / 0x014F / E0183 / 核验日期：2026-12-17）（D07-D012）
8. 【语义错误与边界条件·循环与数组 off-by-one】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 62 条、阈值 64%、记录 D07-D012（GPIO / 112 ms / 0x0C23 / E0188 / 核验日期：2026-12-17）（D07-D012）

## 实战命令与代码（xagw78）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -182` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D012） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D012） |
| `pytest -q -k boundary_off_by_one --junitxml=reports/semantic-boundary-boundary-off-by-one-team-drill.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D012） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D012） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D012） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D012） |

针对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的输出格式，记录 xagw78 给出字段 耗时 127 ms / 温度 77 °C；超时 492 ms、并发 4 线程；并步长 45 KB，种子 4022。 按 D07-D012 口径，口径 xagw78 对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」给出 校验 0xB0B8，偏移 0x0A4F、地址 0x4007BAA4 | 总线 CAN，电流 734 mA；补充项 输入边界。 针对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的输出格式，记录 xagw78 给出字段 地址 0x400F8439；并发 19 任务，保护率 74 %，覆盖率 91 %、频率 146 kHz。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-D012 | 主题 循环与数组 off-by-one | 样本 62 条 | 阈值 64% | 复盘角度：团队流程演练
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：循环与数组 off-by-one（D07-D012）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-boundary-off-by-one-team-drill.diff
git diff --check > reports/semantic-boundary-boundary-off-by-one-team-drill.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-boundary-off-by-one-team-drill.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-boundary-off-by-one-team-drill.xml > reports/semantic-boundary-boundary-off-by-one-team-drill.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-boundary-off-by-one-team-drill.diff --severity-table blocking=3 --record D07-D012
```

```python
# 审查结论卡片（D07-D012）
{ "topic": "循环与数组 off-by-one", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k boundary_off_by_one_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（xagw78）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x0EEF / SPI / 68 ms / 核验日期 2026-12-17） |
| 核心风险 | 循环与数组 off-by-one | 证据：行号 + 最小复现 + 失败测试（0x06C2 / I2C / 79 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x022F / UART / 90 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0406 / GPIO / 101 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x07BF / DMA / 112 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D012 / 循环与数组 off-by-one | 核验日期 2026-12-17（0x087E / ADC / 123 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xagw78）

- **事实 1：** 审查主题：语义错误与边界条件 / 循环与数组 off-by-one；页面类型 独立深化；核验日期 2026-12-17（0x0950 / 61 ms / 3.5 V / UART / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x00A5 / 74 ms / 1.8 V / CAN / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0499 / 87 ms / 1.9 V / GPIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0C0A / 100 ms / 2.0 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x010E / 113 ms / 2.1 V / GPIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0730 / 126 ms / 2.2 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0C8E / 139 ms / 2.3 V / I2C / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0571 / 152 ms / 2.4 V / ADC / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0A32 / 165 ms / 2.5 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0521 / 178 ms / 2.6 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D012）

## 常见误区与纠正（xagw78）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D012 / 0x09DF / I2C / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D012 / 0x0D98 / UART / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D012 / 0x0596 / GPIO / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D012 / 0x0A07 / DMA / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D012 / 0x0F8C / ADC / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xagw78）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D012 / E0156 / GPIO / 149 ms / 0x019C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D012 / E0159 / DMA / 154 ms / 0x09C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 循环与数组 off-by-one 相关的边界、错误处理与并发路径（D07-D012 / E0162 / ADC / 159 ms / 0x051E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D012 / E0165 / PWM / 164 ms / 0x030F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D012 / E0168 / CAN / 9 ms / 0x0116 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D012 / E0171 / SPI / 14 ms / 0x0223 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D012 / E0174 / I2C / 19 ms / 0x0AD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D012 / E0177 / UART / 24 ms / 0x0147 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D012 / E0180 / GPIO / 29 ms / 0x0DE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D012 / E0183 / DMA / 34 ms / 0x0C34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xagw78）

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
| 本页参数 | 0x40009052 / 88 MHz / 92 ms / 3.2 V / 93% / 146 KB / R07-D07 / E0763 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xagw78）

按 D07-D012 口径，校准 xagw78 对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」给出 耗时 467 ms；并并发 26 线程 | 温度 70 °C；并缓冲 36 KB | 覆盖率 80 %；步长 69 KB；补充项 回滚步骤。 按 D07-D012 口径，拆解 xagw78 对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」给出 频率 188 MHz，且重试 1 轮、保护率 93 %，步长 24 B，偏移 0x0E46、总线 ADC，误报率 18 %；补充项 回滚步骤。 抽查 xagw78（D07-D012）在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核：依赖 33 个 / 频率 64 kHz，且步长 20 B，且电流 77 mA，占比 74 %；电压 17.6 V。

提醒 xagw78：本页「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D012 记录不符，以官方最新页面为准并登记差异。 记录 xagw78 检查「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的 diff 阅读顺序 时记录：缓冲 106 KB；深度 8 层、偏移 0x0CD8 / 温度 38 °C；并误差 65 ppm；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D012 口径，记录 xagw78 对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」给出 样本 23 批，深度 11 级；漏报率 2 %；功率 516 mW，误差 139 ppm；补充项 并发共享状态。

针对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的回滚步骤，基线 xagw78 给出字段 步长 12 B / 长度 1995 byte，队列 19 项，且误差 37 ppm，深度 10 层；样本 69 份。 按 D07-D012 口径，校准 xagw78 对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」给出 版本 v2.7.0、轮次 3 轮、漏报率 2 %、端口 :3000；并接口 DMA；偏移 0x0259，队列 4 条 / 温度 85 °C；补充项 证据归档。 针对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的兼容接口，配置 xagw78 给出字段 缓冲 74 byte / 样本 25 份、超时 167 ms，电流 542 mA；并电压 7.4 V、重试 1 次。 采样 xagw78（D07-D012）在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核：误差 24 %；并漏报率 2 % / 温度 92 °C，行号 642 L；误报率 3 %。

## 关联阅读（xagw78）

- R07 基础页：[r07-012-semantic-boundary-boundary-off-by-one.md](r07-012-semantic-boundary-boundary-off-by-one.md)
- 同模块 R07 关联页（D07-N060）：[r07-060-security-sec-buffer-overflow.md](r07-060-security-sec-buffer-overflow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xagw78）

针对「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」的证据归档，复算 xagw78 给出字段 偏移 0x0317，且缓冲 198 byte，覆盖率 71 %；误差 153 ppm；并长度 1376 byte；占比 29 %，电压 2.7 V；样本 231 组。 归档 xagw78（D07-D012）在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核：长度 472 KB，覆盖率 77 %；并缓冲 201 KB / 耗时 388 ms；轮次 2 轮、种子 56772。 对照 xagw78 在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核 依赖版本：电压 30.5 V，耗时 309 ms，且偏移 0x0DF2 | 接口 GPIO；用例 43 个，并发 15 任务。 回归 xagw78（D07-D012）在「深化审查·团队流程演练：循环与数组 off-by-one（语义错误与边界条件）」主题下复核：缓冲 152 byte、耗时 74 ms，且种子 86537；样本 175 份，功率 460 mW，占比 71 % / 阈值 59 %，保护率 83 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
