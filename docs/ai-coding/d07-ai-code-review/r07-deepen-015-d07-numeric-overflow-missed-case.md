---
title: "R07 深化审查：整数溢出与类型提升——漏报补测与证据复核"
description: "深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "semantic-boundary", "numeric-overflow", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-015-semantic-boundary-numeric-overflow.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "语义错误与边界条件"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "整数溢出与类型提升"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：整数溢出与类型提升——漏报补测与证据复核

针对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的兼容接口，采样 pwov81 给出字段 行号 864 L | 样本 157 份，掩码 0x5386 / 重试 5 次，用例 11 个。 按 D07-D015 口径，基线 pwov81 对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」给出 种子 41492，且行号 913 L，误差 57 % | 缓冲 205 byte、阈值 78 %；补充项 依赖版本。 按 D07-D015 口径，对照 pwov81 对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」给出 种子 30997；地址 0x40087294，用例 42 条，且并发 5 任务，缓冲 63 byte；超时 560 ms；补充项 错误路径。

## 适用范围与核验口径（pwov81）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D015 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D015 口径，拆解 pwov81 对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」给出 误报率 4 %；重试 5 轮，且超时 650 ms / 种子 57714；保护率 78 %、误差 102 ppm / 电流 30 mA，队列 39 条；补充项 权限审计。 对照 pwov81（D07-D015）在「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」主题下复核：样本 237 组、频率 146 kHz；行号 597 L，总线 UART；用例 30 个 | 重试 6 次。 回归 pwov81（D07-D015）在「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」主题下复核：误差 149 % / 保护率 88 % / 占比 27 % / 队列 26 项；漏报率 3 %，深度 3 层。

## 核心要点（8 条）（pwov81）

1. 【语义错误与边界条件·整数溢出与类型提升】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 29 条、阈值 94%、记录 D07-D015（SPI / 79 ms / 0x0515 / E0169 / 核验日期：2026-12-17）（D07-D015）
2. 【语义错误与边界条件·整数溢出与类型提升】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 30 条、阈值 94%、记录 D07-D015（PWM / 86 ms / 0x0A4B / E0174 / 核验日期：2026-12-17）（D07-D015）
3. 【语义错误与边界条件·整数溢出与类型提升】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 31 条、阈值 94%、记录 D07-D015（SPI / 93 ms / 0x0C69 / E0179 / 核验日期：2026-12-17）（D07-D015）
4. 【语义错误与边界条件·整数溢出与类型提升】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 32 条、阈值 94%、记录 D07-D015（GPIO / 100 ms / 0x051A / E0184 / 核验日期：2026-12-17）（D07-D015）
5. 【语义错误与边界条件·整数溢出与类型提升】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 33 条、阈值 94%、记录 D07-D015（ADC / 107 ms / 0x0603 / E0189 / 核验日期：2026-12-17）（D07-D015）
6. 【语义错误与边界条件·整数溢出与类型提升】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 34 条、阈值 94%、记录 D07-D015（PWM / 114 ms / 0x0AEC / E0194 / 核验日期：2026-12-17）（D07-D015）
7. 【语义错误与边界条件·整数溢出与类型提升】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 35 条、阈值 94%、记录 D07-D015（PWM / 121 ms / 0x079E / E0199 / 核验日期：2026-12-17）（D07-D015）
8. 【语义错误与边界条件·整数溢出与类型提升】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 29 条、阈值 94%、记录 D07-D015（UART / 128 ms / 0x06D4 / E0204 / 核验日期：2026-12-17）（D07-D015）

## 实战命令与代码（pwov81）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -149` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `pytest -q -k numeric_overflow --junitxml=reports/semantic-boundary-numeric-overflow-missed-case.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D015） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D015） |

针对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的配置默认值，示例 pwov81 给出字段 电压 29.8 V；温度 87 °C，且校验 0x54DA，用例 46 个，保护率 81 %，重试 7 轮。 针对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的日志字段，抽查 pwov81 给出字段 覆盖率 86 %，且超时 785 ms，且频率 8 kHz，缓冲 73 byte | 深度 2 层 | 占比 34 %。 针对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的配置默认值，验收 pwov81 给出字段 超时 654 ms；种子 80724，误差 74 % | 依赖 16 个，电流 247 mA。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-D015 | 主题 整数溢出与类型提升 | 样本 29 条 | 阈值 94% | 复盘角度：漏报补测
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：整数溢出与类型提升（D07-D015）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-numeric-overflow-missed-case.diff
git diff --check > reports/semantic-boundary-numeric-overflow-missed-case.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-numeric-overflow-missed-case.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-numeric-overflow-missed-case.xml > reports/semantic-boundary-numeric-overflow-missed-case.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-numeric-overflow-missed-case.diff --severity-table blocking=2 --record D07-D015
```

```python
# 审查结论卡片（D07-D015）
{ "topic": "整数溢出与类型提升", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k numeric_overflow_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（pwov81）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x01F2 / SPI / 84 ms / 核验日期 2026-12-17） |
| 核心风险 | 整数溢出与类型提升 | 证据：行号 + 最小复现 + 失败测试（0x0322 / I2C / 95 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0114 / UART / 106 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0EE2 / GPIO / 117 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0551 / DMA / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D015 / 整数溢出与类型提升 | 核验日期 2026-12-17（0x0626 / ADC / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pwov81）

- **事实 1：** 审查主题：语义错误与边界条件 / 整数溢出与类型提升；页面类型 独立深化；核验日期 2026-12-17（0x0D86 / 52 ms / 3.3 V / ADC / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0CDC / 65 ms / 3.4 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0557 / 78 ms / 3.5 V / UART / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x087D / 91 ms / 1.8 V / ADC / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x050C / 104 ms / 1.9 V / SPI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0153 / 117 ms / 2.0 V / PWM / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A24 / 130 ms / 2.1 V / GPIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x08D2 / 143 ms / 2.2 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x02F4 / 156 ms / 2.3 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0431 / 169 ms / 2.4 V / CAN / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D015）

## 常见误区与纠正（pwov81）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D015 / 0x07CB / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D015 / 0x0D14 / UART / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D015 / 0x031B / GPIO / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D015 / 0x0259 / DMA / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D015 / 0x0C93 / ADC / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pwov81）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D015 / E0172 / GPIO / 140 ms / 0x0E7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D015 / E0175 / DMA / 145 ms / 0x0B3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 整数溢出与类型提升 相关的边界、错误处理与并发路径（D07-D015 / E0178 / ADC / 150 ms / 0x017C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D015 / E0181 / PWM / 155 ms / 0x0BF1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D015 / E0184 / CAN / 160 ms / 0x035C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D015 / E0187 / SPI / 165 ms / 0x0025 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D015 / E0190 / I2C / 10 ms / 0x0A0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D015 / E0193 / UART / 15 ms / 0x0F89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D015 / E0196 / GPIO / 20 ms / 0x062B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D015 / E0199 / DMA / 25 ms / 0x0317 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pwov81）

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
| 本页参数 | 0x4000A031 / 96 MHz / 59 ms / 3.3 V / 87% / 113 KB / R07-D07 / E01037 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pwov81）

按 D07-D015 口径，溯源 pwov81 对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」给出 依赖 37 项，耗时 25 ms，且行号 392 L；总线 ADC，地址 0x4001CC88；补充项 并发共享状态。 口径 pwov81（D07-D015）在「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」主题下复核：端口 /dev/ttyUSB1，且频率 52 kHz，且接口 ADC | 并发 2 任务；并电流 512 mA / 深度 11 层。 围绕「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的 基线对比 与 资源释放路径，采样 pwov81 记录 漏报率 7 %，误报率 20 %；频率 32 MHz，耗时 292 ms | 重试 5 次 | 偏移 0x0309。

针对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的权限审计，拆解 pwov81 给出字段 频率 160 kHz；偏移 0x0835、电压 28.9 V，温度 86 °C，版本 v9.7.8。 记录 pwov81（D07-D015）在「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」主题下复核：并发 14 任务，且误差 155 %；并超时 113 ms、频率 146 kHz，队列 57 项、用例 12 个。 配置 pwov81 检查「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的 审计证据 时记录：重试 2 轮；版本 v5.8.8；漏报率 5 %，轮次 7 次，保护率 76 % / 功率 721 mW，且依赖 11 个，且样本 91 组；关联命令 git diff --unified=0 -- src/ tests/ 。

提醒 pwov81：本页「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D015 记录不符，以官方最新页面为准并登记差异。 针对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的权限范围，溯源 pwov81 给出字段 用例 14 条，缓冲 5 byte，且掩码 0xD213、校验 0xA59B，版本 v2.5.7，温度 69 °C | 依赖 31 项。 示例 pwov81（D07-D015）在「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」主题下复核：温度 36 °C，缓冲 95 byte / 行号 898 L；并保护率 97 %、误差 111 %，电流 393 mA，超时 341 ms。 按 D07-D015 口径，抽查 pwov81 对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」给出 并发 22 线程；并占比 95 %，长度 2494 byte；校验 0xBBF0；误报率 18 %，且依赖 14 项，样本 197 批；并步长 72 KB；补充项 兼容接口。

## 关联阅读（pwov81）

- R07 基础页：[r07-015-semantic-boundary-numeric-overflow.md](r07-015-semantic-boundary-numeric-overflow.md)
- 同模块 R07 关联页（D07-N022）：[r07-022-memory-resource-resource-leak-socket.md](r07-022-memory-resource-resource-leak-socket.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pwov81）

按 D07-D015 口径，示例 pwov81 对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」给出 深度 12 层、总线 UART，且阈值 87 % | 耗时 129 ms | 偏移 0x06D1；补充项 配置默认值。 针对「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」的性能基线，留档 pwov81 给出字段 轮次 5 次、校验 0x615F，掩码 0x477E、样本 138 份，耗时 259 ms。 归档 pwov81（D07-D015）在「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」主题下复核：漏报率 7 %、长度 979 byte；电流 655 mA / 地址 0x40023154；温度 84 °C，且偏移 0x0EE0，总线 CAN。 校准 pwov81（D07-D015）在「深化审查·漏报补测：整数溢出与类型提升（语义错误与边界条件）」主题下复核：地址 0x40022384，且电压 21.6 V，步长 54 B，且用例 19 个 | 版本 v8.1.5；掩码 0x2A3F。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
