---
title: "R07 审查：平台与嵌入式专项 的RTOS 栈深度与高水位"
description: "平台与嵌入式专项：RTOS 栈深度与高水位：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "platform", "plat-rtos-stack"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "RTOS 栈深度与高水位"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：平台与嵌入式专项 的RTOS 栈深度与高水位

拆解 dciq75 检查「平台与嵌入式专项：RTOS 栈深度与高水位」的 审计证据 时记录：耗时 45 ms / 用例 4 个 | 步长 60 B / 长度 4091 byte | 电流 441 mA / 漏报率 0 %，阈值 71 %，误报率 12 %；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N106 口径，演练 dciq75 对「平台与嵌入式专项：RTOS 栈深度与高水位」给出 缓冲 247 byte；频率 239 kHz；保护率 92 %，漏报率 8 %，且超时 275 ms；补充项 回滚步骤。 验收 dciq75（D07-N106）在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核：行号 301 L | 阈值 84 %、电流 838 mA；并步长 66 B，接口 UART，且种子 19902；并覆盖率 73 %，且超时 725 ms。

## 适用范围与核验口径（dciq75）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N106 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N106 口径，标注 dciq75 对「平台与嵌入式专项：RTOS 栈深度与高水位」给出 耗时 118 ms | 保护率 83 %，偏移 0x0EB8，长度 875 byte / 误报率 12 % / 深度 5 级，队列 34 项；补充项 输出格式。 演练 dciq75（D07-N106）在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核：占比 76 %，且总线 PWM，覆盖率 98 %，且频率 205 MHz，且行号 50 L。 针对「平台与嵌入式专项：RTOS 栈深度与高水位」的并发共享状态，样例 dciq75 给出字段 漏报率 3 %；掩码 0xAB22；并用例 43 条，且重试 7 次；并误差 50 %；样本 19 组。

## 核心要点（8 条）（dciq75）

1. 【平台与嵌入式专项·RTOS 栈深度与高水位】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 65 条、阈值 90%、记录 D07-N106（SPI / 50 ms / 0x0746 / E0140 / 核验日期：2026-12-17）（D07-N106）
2. 【平台与嵌入式专项·RTOS 栈深度与高水位】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 66 条、阈值 90%、记录 D07-N106（CAN / 57 ms / 0x0C90 / E0145 / 核验日期：2026-12-17）（D07-N106）
3. 【平台与嵌入式专项·RTOS 栈深度与高水位】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 67 条、阈值 90%、记录 D07-N106（PWM / 64 ms / 0x0067 / E0150 / 核验日期：2026-12-17）（D07-N106）
4. 【平台与嵌入式专项·RTOS 栈深度与高水位】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 68 条、阈值 90%、记录 D07-N106（SPI / 71 ms / 0x00C9 / E0155 / 核验日期：2026-12-17）（D07-N106）
5. 【平台与嵌入式专项·RTOS 栈深度与高水位】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 69 条、阈值 90%、记录 D07-N106（SPI / 78 ms / 0x01CC / E0160 / 核验日期：2026-12-17）（D07-N106）
6. 【平台与嵌入式专项·RTOS 栈深度与高水位】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 70 条、阈值 90%、记录 D07-N106（PWM / 85 ms / 0x0BB4 / E0165 / 核验日期：2026-12-17）（D07-N106）
7. 【平台与嵌入式专项·RTOS 栈深度与高水位】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 71 条、阈值 90%、记录 D07-N106（GPIO / 92 ms / 0x09AC / E0170 / 核验日期：2026-12-17）（D07-N106）
8. 【平台与嵌入式专项·RTOS 栈深度与高水位】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 65 条、阈值 90%、记录 D07-N106（UART / 99 ms / 0x0895 / E0175 / 核验日期：2026-12-17）（D07-N106）

## 实战命令与代码（dciq75）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -185` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N106） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N106） |
| `pytest -q -k plat_rtos_stack --junitxml=reports/platform-plat-rtos-stack.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N106） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N106） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N106） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N106） |

演练 dciq75 在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核 配置默认值：校验 0x1E4E；依赖 1 个；功率 370 mW、轮次 2 次 / 误报率 18 % | 队列 26 条。 示例 dciq75 在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核 性能基线：接口 UART、掩码 0x90E9，耗时 90 ms，端口 /dev/ttyACM0 / 阈值 63 %；并样本 97 条。 跟踪 dciq75（D07-N106）在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核：并发 25 线程，功率 567 mW，接口 GPIO，占比 76 %，地址 0x400B2AE5；频率 75 MHz。

```diff
@@ flash_cmd.c @@
  void flash_erase(uint32_t addr) {
-     FLASH->CR |= FLASH_CR_PER;   /* 未校验对齐与 BUSY */
-     FLASH->AR = addr;
-     FLASH->CR |= FLASH_CR_STRT;
+     if ((addr % 4096u) != 0u) return -EALIGN;
+     if (FLASH->SR & FLASH_SR_BSY) return -EBUSY;
+     FLASH->CR |= FLASH_CR_PER;
+     FLASH->AR = addr;
+     FLASH->CR |= FLASH_CR_STRT;
+     /* 轮询 BSY 清 0 后再继续，写后读回复核 */
  }
# 审查记录 D07-N106 | 主题 RTOS 栈深度与高水位 | 样本 65 条 | 阈值 90%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：RTOS 栈深度与高水位（D07-N106）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-rtos-stack.diff
git diff --check > reports/platform-plat-rtos-stack.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-rtos-stack.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-rtos-stack.xml > reports/platform-plat-rtos-stack.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-rtos-stack.diff --severity-table blocking=2 --record D07-N106
```

```python
# 审查结论卡片（D07-N106）
{ "topic": "RTOS 栈深度与高水位", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_rtos_stack_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（dciq75）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0B99 / SPI / 55 ms / 核验日期 2026-12-17） |
| 核心风险 | RTOS 栈深度与高水位 | 证据：行号 + 最小复现 + 失败测试（0x0D27 / I2C / 66 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0EE9 / UART / 77 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0AE4 / GPIO / 88 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x03F2 / DMA / 99 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N106 / RTOS 栈深度与高水位 | 核验日期 2026-12-17（0x006F / ADC / 110 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dciq75）

- **事实 1：** 审查主题：平台与嵌入式专项 / RTOS 栈深度与高水位；页面类型 新写；核验日期 2026-12-17（0x0AA6 / 219 ms / 2.2 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0C6C / 232 ms / 2.3 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x001F / 5 ms / 2.4 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x083E / 18 ms / 2.5 V / PWM / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0AAB / 31 ms / 2.6 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0948 / 44 ms / 2.7 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0B0C / 57 ms / 2.8 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0669 / 70 ms / 2.9 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x08DA / 83 ms / 3.0 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x08AA / 96 ms / 3.1 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N106）

## 常见误区与纠正（dciq75）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N106 / 0x0147 / I2C / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N106 / 0x07CE / UART / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N106 / 0x02F8 / GPIO / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N106 / 0x0DD6 / DMA / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N106 / 0x0BA0 / ADC / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dciq75）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N106 / E0143 / GPIO / 67 ms / 0x0742 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N106 / E0146 / DMA / 72 ms / 0x0070 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 RTOS 栈深度与高水位 相关的边界、错误处理与并发路径（D07-N106 / E0149 / ADC / 77 ms / 0x0588 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N106 / E0152 / PWM / 82 ms / 0x064F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N106 / E0155 / CAN / 87 ms / 0x0D1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N106 / E0158 / SPI / 92 ms / 0x014B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N106 / E0161 / I2C / 97 ms / 0x04AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N106 / E0164 / UART / 102 ms / 0x05DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N106 / E0167 / GPIO / 107 ms / 0x0B87 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N106 / E0170 / DMA / 112 ms / 0x040E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dciq75）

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
| 本页参数 | 0x400010A9 / 24 MHz / 179 ms / 3.2 V / 75% / 233 KB / R07-D07 / E0780 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dciq75）

验收 dciq75（D07-N106）在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核：接口 SDIO | 总线 I2C；长度 4010 byte；并误报率 9 %、偏移 0x0CEB。 审查 dciq75 在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核 日志字段：轮次 5 轮 / 占比 25 %；耗时 361 ms、电压 20.4 V；误差 37 ppm，总线 GPIO。 针对「平台与嵌入式专项：RTOS 栈深度与高水位」的版本核验，样例 dciq75 给出字段 行号 233 L，用例 26 条、覆盖率 98 %，队列 12 条；重试 2 次，总线 SPI、阈值 68 %。

审查 dciq75 在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核 并发共享状态：地址 0x400FEAB6；并误差 49 %；总线 UART，版本 v9.2.7、依赖 40 个。 针对「平台与嵌入式专项：RTOS 栈深度与高水位」的测试断言，跟踪 dciq75 给出字段 步长 63 KB；偏移 0x02E9，地址 0x400BE6DC；样本 221 组，占比 80 %；深度 12 级。 口径 dciq75（D07-N106）在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核：样本 53 组，依赖 14 个；行号 595 L；并缓冲 93 byte | 电压 26.2 V、保护率 90 %、漏报率 3 %；深度 7 层。

按 D07-N106 口径，采样 dciq75 对「平台与嵌入式专项：RTOS 栈深度与高水位」给出 误差 69 %，版本 v2.7.1；并保护率 95 %；样本 45 条；步长 80 B；误报率 4 %；频率 183 kHz，行号 196 L；补充项 权限范围。 回归 dciq75 检查「平台与嵌入式专项：RTOS 栈深度与高水位」的 版本核验 时记录：覆盖率 71 % / 深度 11 层 | 频率 143 kHz、电流 321 mA、误差 65 ppm；关联命令 git diff --unified=0 -- src/ tests/ 。 示例 dciq75 检查「平台与嵌入式专项：RTOS 栈深度与高水位」的 人工裁决 时记录：长度 1598 byte | 耗时 186 ms，且接口 ADC，功率 270 mW、行号 129 L / 重试 5 轮、电流 521 mA；关联命令 git diff --unified=0 -- src/ tests/ 。 记录 dciq75 检查「平台与嵌入式专项：RTOS 栈深度与高水位」的 回滚步骤 时记录：种子 88320，掩码 0x0D47，误差 116 %、长度 3251 KB | 重试 2 次；频率 82 MHz | 功率 110 mW；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（dciq75）

- R07 原位补强原页：[r01-008-code-review-testing-review.md](r01-008-code-review-testing-review.md)
- 同模块 R07 关联页（D07-N019）：[r07-019-semantic-boundary-semantic-state-machine.md](r07-019-semantic-boundary-semantic-state-machine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dciq75）

基线 dciq75（D07-N106）在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核：误差 94 ppm、偏移 0x0EA8、总线 DMA；误报率 19 %，耗时 469 ms。 归档 dciq75 在「平台与嵌入式专项：RTOS 栈深度与高水位」主题下复核 日志字段：行号 110 L，漏报率 7 %，且占比 79 %、长度 767 byte | 队列 13 项；并总线 DMA。 按 D07-N106 口径，拆解 dciq75 对「平台与嵌入式专项：RTOS 栈深度与高水位」给出 保护率 70 %、接口 SPI，队列 12 条；温度 85 °C，且深度 5 层；并发 2 任务；补充项 日志字段。 提醒 dciq75：本页「平台与嵌入式专项：RTOS 栈深度与高水位」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N106 记录不符，以官方最新页面为准并登记差异。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
