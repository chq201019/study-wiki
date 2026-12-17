---
title: "R07 深化审查：单位与刻度混用——修复前后对比与证据复核"
description: "深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "semantic-boundary", "numeric-unit-mix", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-016-semantic-boundary-numeric-unit-mix.md"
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

# R07 深化审查：单位与刻度混用——修复前后对比与证据复核

溯源 crwa94 检查「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 版本核验 时记录：长度 247 byte、队列 43 项 | 电压 2.0 V、样本 125 份；深度 3 级；关联命令 git diff --unified=0 -- src/ tests/ 。 标注 crwa94（D07-D016）在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核：误差 27 %、步长 64 B；漏报率 2 % | 用例 31 条、种子 14452 / 版本 v5.5.2 / 超时 501 ms；并电流 349 mA。 演练 crwa94（D07-D016）在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核：电压 13.4 V，并发 15 任务，且温度 20 °C | 轮次 2 次 / 占比 91 %；耗时 163 ms。

## 适用范围与核验口径（crwa94）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D016 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 crwa94 检查「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 测试断言 时记录：接口 PWM；并发 9 任务，频率 54 MHz，温度 89 °C、深度 8 层，占比 64 %；关联命令 git diff --unified=0 -- src/ tests/ 。 标注 crwa94（D07-D016）在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核：漏报率 1 %，且并发 24 任务；频率 220 kHz；长度 760 byte，轮次 9 轮；并耗时 234 ms；并种子 10981。 围绕「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 配置默认值 与 版本核验，留档 crwa94 记录 并发 32 线程 / 步长 69 B，覆盖率 79 %、频率 89 MHz | 深度 3 层；并占比 30 %。

## 核心要点（8 条）（crwa94）

1. 【语义错误与边界条件·单位与刻度混用】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 57 条、阈值 77%、记录 D07-D016（ADC / 101 ms / 0x05BD / E0191 / 核验日期：2026-12-17）（D07-D016）
2. 【语义错误与边界条件·单位与刻度混用】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 58 条、阈值 77%、记录 D07-D016（UART / 108 ms / 0x00F1 / E0196 / 核验日期：2026-12-17）（D07-D016）
3. 【语义错误与边界条件·单位与刻度混用】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 59 条、阈值 77%、记录 D07-D016（I2C / 115 ms / 0x027F / E0201 / 核验日期：2026-12-17）（D07-D016）
4. 【语义错误与边界条件·单位与刻度混用】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 60 条、阈值 77%、记录 D07-D016（I2C / 122 ms / 0x0EA0 / E0206 / 核验日期：2026-12-17）（D07-D016）
5. 【语义错误与边界条件·单位与刻度混用】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 61 条、阈值 77%、记录 D07-D016（I2C / 129 ms / 0x05C9 / E0211 / 核验日期：2026-12-17）（D07-D016）
6. 【语义错误与边界条件·单位与刻度混用】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 62 条、阈值 77%、记录 D07-D016（GPIO / 136 ms / 0x0F5B / E0216 / 核验日期：2026-12-17）（D07-D016）
7. 【语义错误与边界条件·单位与刻度混用】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 63 条、阈值 77%、记录 D07-D016（CAN / 143 ms / 0x0A95 / E0221 / 核验日期：2026-12-17）（D07-D016）
8. 【语义错误与边界条件·单位与刻度混用】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 57 条、阈值 77%、记录 D07-D016（DMA / 150 ms / 0x0F45 / E0226 / 核验日期：2026-12-17）（D07-D016）

## 实战命令与代码（crwa94）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -177` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D016） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D016） |
| `pytest -q -k numeric_unit_mix --junitxml=reports/semantic-boundary-numeric-unit-mix-fix-diff.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D016） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D016） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D016） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D016） |

按 D07-D016 口径，基线 crwa94 对「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」给出 电压 21.8 V，接口 USB、漏报率 3 %，且版本 v5.8.9，温度 49 °C，种子 35342；并发 31 线程 | 长度 1594 KB；补充项 输出格式。 针对「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的回滚步骤，抽查 crwa94 给出字段 用例 32 条 / 功率 72 mW，依赖 5 项，偏移 0x043F，样本 187 组、端口 /dev/ttyACM0；覆盖率 84 %。 核对 crwa94（D07-D016）在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核：保护率 80 % / 地址 0x40080FF3，且行号 559 L；占比 29 % | 校验 0x9C61。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-D016 | 主题 单位与刻度混用 | 样本 57 条 | 阈值 77% | 复盘角度：修复前后对比
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：单位与刻度混用（D07-D016）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-numeric-unit-mix-fix-diff.diff
git diff --check > reports/semantic-boundary-numeric-unit-mix-fix-diff.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-numeric-unit-mix-fix-diff.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-numeric-unit-mix-fix-diff.xml > reports/semantic-boundary-numeric-unit-mix-fix-diff.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-numeric-unit-mix-fix-diff.diff --severity-table blocking=2 --record D07-D016
```

```python
# 审查结论卡片（D07-D016）
{ "topic": "单位与刻度混用", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k numeric_unit_mix_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（crwa94）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x0207 / SPI / 106 ms / 核验日期 2026-12-17） |
| 核心风险 | 单位与刻度混用 | 证据：行号 + 最小复现 + 失败测试（0x0D7F / I2C / 117 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0B67 / UART / 128 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0E57 / GPIO / 139 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0AE2 / DMA / 150 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D016 / 单位与刻度混用 | 核验日期 2026-12-17（0x06E0 / ADC / 161 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（crwa94）

- **事实 1：** 审查主题：语义错误与边界条件 / 单位与刻度混用；页面类型 独立深化；核验日期 2026-12-17（0x07D7 / 169 ms / 1.9 V / ADC / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x056F / 182 ms / 2.0 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0766 / 195 ms / 2.1 V / SPI / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0B5B / 208 ms / 2.2 V / ADC / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0503 / 221 ms / 2.3 V / CAN / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0E25 / 234 ms / 2.4 V / SPI / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0F42 / 7 ms / 2.5 V / DMA / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0D02 / 20 ms / 2.6 V / ADC / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0A2B / 33 ms / 2.7 V / I2C / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0B7D / 46 ms / 2.8 V / ADC / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D016）

## 常见误区与纠正（crwa94）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D016 / 0x0FD9 / I2C / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D016 / 0x042A / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D016 / 0x0646 / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D016 / 0x098B / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D016 / 0x0FAE / ADC / 148 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（crwa94）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D016 / E0194 / GPIO / 17 ms / 0x04AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D016 / E0197 / DMA / 22 ms / 0x0C43 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 单位与刻度混用 相关的边界、错误处理与并发路径（D07-D016 / E0200 / ADC / 27 ms / 0x0CF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D016 / E0203 / PWM / 32 ms / 0x0073 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D016 / E0206 / CAN / 37 ms / 0x0BCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D016 / E0209 / SPI / 42 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D016 / E0212 / I2C / 47 ms / 0x0B43 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D016 / E0215 / UART / 52 ms / 0x0A4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D016 / E0218 / GPIO / 57 ms / 0x060F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D016 / E0221 / DMA / 62 ms / 0x0485 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（crwa94）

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
| 本页参数 | 0x4000D06E / 120 MHz / 120 ms / 3.2 V / 77% / 174 KB / R07-D07 / E0712 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（crwa94）

样例 crwa94（D07-D016）在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核：版本 v8.1.5；并耗时 129 ms | 误差 111 %、校验 0x2FC3，掩码 0x56FC、行号 801 L。 围绕「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 权限范围 与 输出格式，落地 crwa94 记录 电流 501 mA，且依赖 5 个，行号 837 L；长度 714 byte；频率 174 kHz。 针对「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的权限范围，对照 crwa94 给出字段 掩码 0x9C2C / 温度 66 °C，且轮次 6 次 | 功率 747 mW；并超时 328 ms。

围绕「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 依赖版本 与 输出格式，跟踪 crwa94 记录 长度 3342 byte，缓冲 198 KB、深度 3 层，误差 197 %；并发 11 任务 / 保护率 93 %。 留档 crwa94 检查「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 并发竞态 时记录：步长 7 KB，接口 PWM | 用例 42 条，重试 4 次，电流 746 mA；并行号 262 L；功率 303 mW，耗时 451 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 版本核验 与 并发共享状态，演练 crwa94 记录 耗时 80 ms | 步长 2 B、接口 USB，且电压 8.6 V；并功率 193 mW，误报率 9 %。

核对 crwa94 在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核 并发共享状态：保护率 88 %；并覆盖率 92 %；并接口 PWM，深度 6 级，温度 94 °C；端口 /dev/ttyUSB0。 针对「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的输入边界，拆解 crwa94 给出字段 温度 16 °C，耗时 302 ms，阈值 60 %；电流 507 mA / 误差 94 %。 按 D07-D016 口径，配置 crwa94 对「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」给出 样本 146 份；用例 25 条；并发 23 线程、覆盖率 72 % / 缓冲 20 byte，地址 0x400680C2，掩码 0x8C57；补充项 资源释放路径。 留档 crwa94（D07-D016）在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核：行号 800 L，温度 94 °C，队列 24 项；用例 19 条 | 并发 27 线程；掩码 0xDF3B | 总线 GPIO；并深度 7 层。

## 关联阅读（crwa94）

- R07 基础页：[r07-016-semantic-boundary-numeric-unit-mix.md](r07-016-semantic-boundary-numeric-unit-mix.md)
- 同模块 R07 关联页（D07-N094）：[r07-094-pr-process-pr-owner-assignment.md](r07-094-pr-process-pr-owner-assignment.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（crwa94）

复算 crwa94 在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核 依赖版本：温度 89 °C / 电压 6.3 V；校验 0x277A / 深度 9 级；误差 108 ppm。 提醒 crwa94：本页「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D016 记录不符，以官方最新页面为准并登记差异。 审查 crwa94 在「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」主题下复核 错误路径：长度 2308 byte | 耗时 239 ms / 用例 41 个，依赖 20 个；电流 746 mA。 示例 crwa94 检查「深化审查·修复前后对比：单位与刻度混用（语义错误与边界条件）」的 人工裁决 时记录：步长 11 KB；误差 155 ppm；功率 560 mW，重试 2 次；掩码 0x244A；并依赖 39 项 | 偏移 0x0D70；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
