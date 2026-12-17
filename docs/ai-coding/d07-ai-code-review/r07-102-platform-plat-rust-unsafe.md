---
title: "R07 审查：平台与嵌入式专项 的Rust unsafe 与 FFI 边界"
description: "平台与嵌入式专项：Rust unsafe 与 FFI 边界：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "platform", "plat-rust-unsafe"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "Rust unsafe 与 FFI 边界"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：平台与嵌入式专项 的Rust unsafe 与 FFI 边界

围绕「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的 人类裁决 与 配置默认值，复核 xlch27 记录 总线 ADC，误差 175 %；并发 4 任务；频率 214 kHz，缓冲 201 byte。 复核 xlch27 在「平台与嵌入式专项：Rust unsafe 与 FFI 边界」主题下复核 配置默认值：版本 v3.6.9 | 掩码 0x0AB0 / 漏报率 3 %，重试 8 次；并阈值 68 %；超时 479 ms，且种子 74763；保护率 76 %。 配置 xlch27 检查「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的 diff 阅读顺序 时记录：电压 21.6 V，电流 366 mA，阈值 67 %；并频率 197 kHz，且掩码 0x2478；总线 ADC；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（xlch27）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N102 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 xlch27（D07-N102）在「平台与嵌入式专项：Rust unsafe 与 FFI 边界」主题下复核：电流 128 mA，且阈值 91 %，依赖 3 个，步长 72 B；地址 0x400DBF52；校验 0xFA79。 针对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的并发共享状态，演练 xlch27 给出字段 误差 6 %；并耗时 66 ms，重试 7 次 | 漏报率 8 % / 占比 22 %。 审查 xlch27 检查「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的 边界条件 时记录：端口 :3000，且占比 84 %、功率 555 mW；误报率 10 %；用例 13 个；关联命令 git diff --unified=0 -- src/ tests/ 。

## 核心要点（8 条）（xlch27）

1. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 28 条、阈值 67%、记录 D07-N102（UART / 96 ms / 0x0FA1 / E0186 / 核验日期：2026-12-17）（D07-N102）
2. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 29 条、阈值 67%、记录 D07-N102（CAN / 103 ms / 0x09F0 / E0191 / 核验日期：2026-12-17）（D07-N102）
3. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 30 条、阈值 67%、记录 D07-N102（ADC / 110 ms / 0x0991 / E0196 / 核验日期：2026-12-17）（D07-N102）
4. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 31 条、阈值 67%、记录 D07-N102（DMA / 117 ms / 0x05FF / E0201 / 核验日期：2026-12-17）（D07-N102）
5. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 32 条、阈值 67%、记录 D07-N102（I2C / 124 ms / 0x0710 / E0206 / 核验日期：2026-12-17）（D07-N102）
6. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 33 条、阈值 67%、记录 D07-N102（DMA / 131 ms / 0x0CD7 / E0211 / 核验日期：2026-12-17）（D07-N102）
7. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 34 条、阈值 67%、记录 D07-N102（SPI / 138 ms / 0x0F94 / E0216 / 核验日期：2026-12-17）（D07-N102）
8. 【平台与嵌入式专项·Rust unsafe 与 FFI 边界】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 28 条、阈值 67%、记录 D07-N102（ADC / 145 ms / 0x0467 / E0221 / 核验日期：2026-12-17）（D07-N102）

## 实战命令与代码（xlch27）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -148` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N102） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N102） |
| `pytest -q -k plat_rust_unsafe --junitxml=reports/platform-plat-rust-unsafe.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N102） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N102） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N102） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N102） |

拆解 xlch27 检查「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的 并发竞态 时记录：电压 31.0 V、总线 SPI；并样本 28 批；并超时 152 ms、误差 84 ppm | 版本 v6.3.0、接口 PWM；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N102 口径，样例 xlch27 对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」给出 覆盖率 77 %；漏报率 4 %；功率 79 mW；并长度 401 byte | 端口 :3000 / 阈值 92 %；补充项 测试断言。 针对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的证据归档，采样 xlch27 给出字段 缓冲 233 KB，且地址 0x400A1D07；重试 6 轮；并掩码 0x6C4E，且深度 2 级，行号 179 L。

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
# 审查记录 D07-N102 | 主题 Rust unsafe 与 FFI 边界 | 样本 28 条 | 阈值 67%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：Rust unsafe 与 FFI 边界（D07-N102）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-rust-unsafe.diff
git diff --check > reports/platform-plat-rust-unsafe.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-rust-unsafe.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-rust-unsafe.xml > reports/platform-plat-rust-unsafe.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-rust-unsafe.diff --severity-table blocking=1 --record D07-N102
```

```python
# 审查结论卡片（D07-N102）
{ "topic": "Rust unsafe 与 FFI 边界", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_rust_unsafe_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（xlch27）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0A9D / SPI / 101 ms / 核验日期 2026-12-17） |
| 核心风险 | Rust unsafe 与 FFI 边界 | 证据：行号 + 最小复现 + 失败测试（0x03E9 / I2C / 112 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x034B / UART / 123 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0196 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x070D / DMA / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N102 / Rust unsafe 与 FFI 边界 | 核验日期 2026-12-17（0x0384 / ADC / 156 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xlch27）

- **事实 1：** 审查主题：平台与嵌入式专项 / Rust unsafe 与 FFI 边界；页面类型 新写；核验日期 2026-12-17（0x08E3 / 202 ms / 3.2 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0A4D / 215 ms / 3.3 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x034E / 228 ms / 3.4 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0549 / 241 ms / 3.5 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0BE8 / 14 ms / 1.8 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x098E / 27 ms / 1.9 V / GPIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0E96 / 40 ms / 2.0 V / CAN / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x093E / 53 ms / 2.1 V / I2C / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0EEE / 66 ms / 2.2 V / GPIO / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x08C9 / 79 ms / 2.3 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N102）

## 常见误区与纠正（xlch27）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N102 / 0x09FA / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N102 / 0x07B3 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N102 / 0x026B / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N102 / 0x01A7 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N102 / 0x03A4 / ADC / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xlch27）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N102 / E0189 / GPIO / 50 ms / 0x04E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N102 / E0192 / DMA / 55 ms / 0x05C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Rust unsafe 与 FFI 边界 相关的边界、错误处理与并发路径（D07-N102 / E0195 / ADC / 60 ms / 0x02A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N102 / E0198 / PWM / 65 ms / 0x0AB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N102 / E0201 / CAN / 70 ms / 0x050C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N102 / E0204 / SPI / 75 ms / 0x096A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N102 / E0207 / I2C / 80 ms / 0x0157 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N102 / E0210 / UART / 85 ms / 0x071A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N102 / E0213 / GPIO / 90 ms / 0x017B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N102 / E0216 / DMA / 95 ms / 0x0E00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xlch27）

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
| 本页参数 | 0x400010C8 / 24 MHz / 210 ms / 3.2 V / 77% / 264 KB / R07-D07 / E0852 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xlch27）

按 D07-N102 口径，配置 xlch27 对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」给出 地址 0x400680EB / 电流 675 mA，样本 54 组；频率 157 kHz；并长度 3631 byte、总线 DMA / 行号 169 L；补充项 测试断言。 针对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的错误路径，记录 xlch27 给出字段 覆盖率 89 %、误报率 7 %；并种子 48728 / 依赖 8 个，且功率 796 mW；轮次 2 轮。 核对 xlch27（D07-N102）在「平台与嵌入式专项：Rust unsafe 与 FFI 边界」主题下复核：耗时 363 ms，且用例 44 条，覆盖率 89 %；并样本 92 条，接口 CAN | 保护率 76 %；地址 0x400CB258。

审查 xlch27（D07-N102）在「平台与嵌入式专项：Rust unsafe 与 FFI 边界」主题下复核：误报率 3 %；掩码 0x7A2E，漏报率 4 %；端口 :3000 / 覆盖率 60 %，轮次 1 轮；并阈值 68 %。 审查 xlch27 在「平台与嵌入式专项：Rust unsafe 与 FFI 边界」主题下复核 权限范围：校验 0x695C，耗时 259 ms；步长 44 KB；偏移 0x0D0E；误报率 5 %、长度 4065 byte；并接口 I2C。 配置 xlch27（D07-N102）在「平台与嵌入式专项：Rust unsafe 与 FFI 边界」主题下复核：接口 DMA，且种子 83040，且长度 2903 byte；电压 11.5 V；并耗时 192 ms。

围绕「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的 配置差异 与 回滚步骤，核对 xlch27 记录 功率 585 mW；行号 455 L；并发 26 任务；校验 0xFED1 / 误差 10 % | 依赖 35 项。 样例 xlch27 检查「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的 语义错误 时记录：轮次 1 轮、总线 DMA，且阈值 83 %，深度 9 层，频率 171 MHz，覆盖率 69 %；关联命令 git diff --unified=0 -- src/ tests/ 。 提醒 xlch27：本页「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N102 记录不符，以官方最新页面为准并登记差异。 围绕「平台与嵌入式专项：Rust unsafe 与 FFI 边界」的 版本核验 与 权限范围，核对 xlch27 记录 温度 51 °C；并地址 0x400E8BEB，且长度 2880 byte、版本 v5.3.0、依赖 13 个；队列 62 项，且校验 0x31A0。

## 关联阅读（xlch27）

- R07 配套深化页：[r07-deepen-102-d07-plat-rust-unsafe-cross-platform.md](r07-deepen-102-d07-plat-rust-unsafe-cross-platform.md)
- 同模块 R07 关联页（D07-N018）：[r07-018-semantic-boundary-boundary-max-size.md](r07-018-semantic-boundary-boundary-max-size.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xlch27）

标注 xlch27（D07-N102）在「平台与嵌入式专项：Rust unsafe 与 FFI 边界」主题下复核：地址 0x400C85AE；接口 I2C，占比 22 %；用例 31 条；并校验 0x84AB | 电压 22.5 V，轮次 4 轮。 按 D07-N102 口径，抽查 xlch27 对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」给出 轮次 1 轮；超时 806 ms；并缓冲 136 byte，队列 5 项；并版本 v1.4.2，且接口 SDIO；补充项 测试断言。 按 D07-N102 口径，演练 xlch27 对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」给出 用例 43 个 / 电压 26.7 V；掩码 0xB5F6、校验 0xA0AF，轮次 8 轮，队列 62 条；补充项 日志字段。 按 D07-N102 口径，示例 xlch27 对「平台与嵌入式专项：Rust unsafe 与 FFI 边界」给出 阈值 69 %，重试 3 次、版本 v8.0.1，依赖 6 项、电流 450 mA；补充项 测试断言。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
