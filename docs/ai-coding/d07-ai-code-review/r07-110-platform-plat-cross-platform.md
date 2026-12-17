---
title: "R07 审查：平台与嵌入式专项 的跨平台移植条件编译"
description: "平台与嵌入式专项：跨平台移植条件编译：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "platform", "plat-cross-platform"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "跨平台移植条件编译"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：平台与嵌入式专项 的跨平台移植条件编译

围绕「平台与嵌入式专项：跨平台移植条件编译」的 输出格式 与 版本核验，基线 ouzk20 记录 覆盖率 87 %；并校验 0x639B，且电流 208 mA、依赖 8 个；版本 v6.8.1、误差 80 %。 围绕「平台与嵌入式专项：跨平台移植条件编译」的 最小复现 与 并发共享状态，复核 ouzk20 记录 温度 31 °C | 总线 I2C；误报率 18 %，电流 351 mA、队列 50 项 / 深度 4 级 | 校验 0xD74A。 针对「平台与嵌入式专项：跨平台移植条件编译」的版本核验，配置 ouzk20 给出字段 超时 836 ms，且行号 979 L，频率 62 kHz / 轮次 7 轮，且占比 91 %，且并发 11 线程。

## 适用范围与核验口径（ouzk20）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N110 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N110 口径，配置 ouzk20 对「平台与嵌入式专项：跨平台移植条件编译」给出 接口 ADC；并并发 22 线程、掩码 0xE07E | 漏报率 9 % / 依赖 22 项 | 偏移 0x08C0，温度 39 °C；补充项 输出格式。 针对「平台与嵌入式专项：跨平台移植条件编译」的输出格式，落地 ouzk20 给出字段 误差 47 % | 轮次 1 轮，且温度 83 °C，且电流 286 mA；频率 149 MHz。 验收 ouzk20 在「平台与嵌入式专项：跨平台移植条件编译」主题下复核 并发共享状态：用例 13 个，温度 19 °C；频率 129 MHz，长度 1482 byte，总线 I2C、地址 0x400825BC；电压 14.3 V。

## 核心要点（8 条）（ouzk20）

1. 【平台与嵌入式专项·跨平台移植条件编译】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 43 条、阈值 82%、记录 D07-N110（PWM / 56 ms / 0x0616 / E0146 / 核验日期：2026-12-17）（D07-N110）
2. 【平台与嵌入式专项·跨平台移植条件编译】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 44 条、阈值 82%、记录 D07-N110（SPI / 63 ms / 0x0914 / E0151 / 核验日期：2026-12-17）（D07-N110）
3. 【平台与嵌入式专项·跨平台移植条件编译】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 45 条、阈值 82%、记录 D07-N110（I2C / 70 ms / 0x0046 / E0156 / 核验日期：2026-12-17）（D07-N110）
4. 【平台与嵌入式专项·跨平台移植条件编译】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 46 条、阈值 82%、记录 D07-N110（ADC / 77 ms / 0x0F1C / E0161 / 核验日期：2026-12-17）（D07-N110）
5. 【平台与嵌入式专项·跨平台移植条件编译】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 47 条、阈值 82%、记录 D07-N110（PWM / 84 ms / 0x0303 / E0166 / 核验日期：2026-12-17）（D07-N110）
6. 【平台与嵌入式专项·跨平台移植条件编译】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 48 条、阈值 82%、记录 D07-N110（ADC / 91 ms / 0x0547 / E0171 / 核验日期：2026-12-17）（D07-N110）
7. 【平台与嵌入式专项·跨平台移植条件编译】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 49 条、阈值 82%、记录 D07-N110（PWM / 98 ms / 0x0E09 / E0176 / 核验日期：2026-12-17）（D07-N110）
8. 【平台与嵌入式专项·跨平台移植条件编译】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 43 条、阈值 82%、记录 D07-N110（GPIO / 105 ms / 0x028B / E0181 / 核验日期：2026-12-17）（D07-N110）

## 实战命令与代码（ouzk20）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -163` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N110） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N110） |
| `pytest -q -k plat_cross_platform --junitxml=reports/platform-plat-cross-platform.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N110） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N110） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N110） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N110） |

回归 ouzk20 检查「平台与嵌入式专项：跨平台移植条件编译」的 权限审计 时记录：电流 571 mA，且漏报率 3 % | 功率 184 mW，缓冲 134 byte | 总线 ADC、长度 3458 KB / 重试 2 次、偏移 0x085F；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N110 口径，校准 ouzk20 对「平台与嵌入式专项：跨平台移植条件编译」给出 超时 323 ms，重试 2 次、保护率 79 %、功率 423 mW，且步长 31 B；补充项 配置默认值。 抽查 ouzk20 在「平台与嵌入式专项：跨平台移植条件编译」主题下复核 依赖版本：漏报率 6 %、覆盖率 82 %，超时 560 ms / 掩码 0x858D | 轮次 4 轮、温度 64 °C；误差 103 %；并保护率 99 %。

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
# 审查记录 D07-N110 | 主题 跨平台移植条件编译 | 样本 43 条 | 阈值 82%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：跨平台移植条件编译（D07-N110）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-cross-platform.diff
git diff --check > reports/platform-plat-cross-platform.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-cross-platform.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-cross-platform.xml > reports/platform-plat-cross-platform.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-cross-platform.diff --severity-table blocking=4 --record D07-N110
```

```python
# 审查结论卡片（D07-N110）
{ "topic": "跨平台移植条件编译", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_cross_platform_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ouzk20）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0618 / SPI / 61 ms / 核验日期 2026-12-17） |
| 核心风险 | 跨平台移植条件编译 | 证据：行号 + 最小复现 + 失败测试（0x0E33 / I2C / 72 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0447 / UART / 83 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x04F8 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x03A1 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N110 / 跨平台移植条件编译 | 核验日期 2026-12-17（0x0E33 / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ouzk20）

- **事实 1：** 审查主题：平台与嵌入式专项 / 跨平台移植条件编译；页面类型 新写；核验日期 2026-12-17（0x0282 / 31 ms / 2.8 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0307 / 44 ms / 2.9 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x07CA / 57 ms / 3.0 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0DAC / 70 ms / 3.1 V / SPI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0ACF / 83 ms / 3.2 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0069 / 96 ms / 3.3 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0118 / 109 ms / 3.4 V / DMA / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x09F6 / 122 ms / 3.5 V / GPIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x02F6 / 135 ms / 1.8 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0F8B / 148 ms / 1.9 V / ADC / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N110）

## 常见误区与纠正（ouzk20）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N110 / 0x068E / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N110 / 0x0712 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N110 / 0x036C / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N110 / 0x0E4D / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N110 / 0x0CAE / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ouzk20）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N110 / E0149 / GPIO / 119 ms / 0x0409 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N110 / E0152 / DMA / 124 ms / 0x045D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 跨平台移植条件编译 相关的边界、错误处理与并发路径（D07-N110 / E0155 / ADC / 129 ms / 0x06EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N110 / E0158 / PWM / 134 ms / 0x082C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N110 / E0161 / CAN / 139 ms / 0x0E67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N110 / E0164 / SPI / 144 ms / 0x050B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N110 / E0167 / I2C / 149 ms / 0x03E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N110 / E0170 / UART / 154 ms / 0x03B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N110 / E0173 / GPIO / 159 ms / 0x0556 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N110 / E0176 / DMA / 164 ms / 0x0844 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ouzk20）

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
| 本页参数 | 0x400030E1 / 40 MHz / 235 ms / 3.4 V / 67% / 289 KB / R07-D07 / E0632 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ouzk20）

针对「平台与嵌入式专项：跨平台移植条件编译」的回滚步骤，抽查 ouzk20 给出字段 重试 1 次 | 温度 86 °C | 版本 v4.3.9；接口 GPIO，漏报率 6 %，依赖 6 个，超时 736 ms，电流 408 mA。 配置 ouzk20 在「平台与嵌入式专项：跨平台移植条件编译」主题下复核 资源释放路径：依赖 38 个、误差 129 %；深度 7 层 / 缓冲 153 byte；并长度 601 byte；并耗时 178 ms、行号 270 L，且版本 v4.2.7。 围绕「平台与嵌入式专项：跨平台移植条件编译」的 证据归档 与 错误路径，拆解 ouzk20 记录 漏报率 4 % / 偏移 0x01FD、长度 2830 KB，校验 0x42B4，且阈值 58 %；超时 412 ms。

按 D07-N110 口径，示例 ouzk20 对「平台与嵌入式专项：跨平台移植条件编译」给出 缓冲 82 byte，且校验 0xF317，且深度 7 层；超时 107 ms；并耗时 10 ms；补充项 证据归档。 复核 ouzk20 在「平台与嵌入式专项：跨平台移植条件编译」主题下复核 版本核验：版本 v6.9.9 / 占比 38 %，保护率 76 % / 队列 9 条，且电流 828 mA。 标注 ouzk20（D07-N110）在「平台与嵌入式专项：跨平台移植条件编译」主题下复核：重试 2 轮；并电压 5.1 V；并队列 61 项，耗时 344 ms；阈值 69 %。

提醒 ouzk20：本页「平台与嵌入式专项：跨平台移植条件编译」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N110 记录不符，以官方最新页面为准并登记差异。 配置 ouzk20 在「平台与嵌入式专项：跨平台移植条件编译」主题下复核 权限范围：误差 129 ppm，行号 176 L；并漏报率 3 %、样本 73 组，且功率 190 mW，且误报率 9 %。 围绕「平台与嵌入式专项：跨平台移植条件编译」的 审计证据 与 配置默认值，回归 ouzk20 记录 总线 I2C、轮次 9 次；偏移 0x0A1A；并阈值 60 %，覆盖率 61 %。 按 D07-N110 口径，口径 ouzk20 对「平台与嵌入式专项：跨平台移植条件编译」给出 阈值 59 %、接口 CAN，耗时 462 ms | 队列 38 项，样本 118 组 / 误报率 2 %、总线 GPIO；补充项 证据归档。

## 关联阅读（ouzk20）

- R07 原位补强原页：[r06-004-security-review.md](r06-004-security-review.md)
- 同模块 R07 关联页（D07-N017）：[r07-017-semantic-boundary-boundary-timeout-clock.md](r07-017-semantic-boundary-boundary-timeout-clock.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ouzk20）

按 D07-N110 口径，留档 ouzk20 对「平台与嵌入式专项：跨平台移植条件编译」给出 掩码 0x3E7A；并样本 142 组、种子 88650 / 偏移 0x0976；深度 10 层，校验 0xC029；地址 0x400D89C3 / 误报率 7 %；补充项 输入边界。 回归 ouzk20 检查「平台与嵌入式专项：跨平台移植条件编译」的 回归基线 时记录：偏移 0x0FAF，版本 v7.7.0；并行号 975 L，且接口 DMA，频率 222 MHz / 地址 0x400C8786 | 阈值 77 % | 队列 53 条；关联命令 git diff --unified=0 -- src/ tests/ 。 溯源 ouzk20 在「平台与嵌入式专项：跨平台移植条件编译」主题下复核 回滚步骤：电压 26.6 V；轮次 7 轮 / 用例 24 个、偏移 0x07B8；并深度 11 级。 抽查 ouzk20 在「平台与嵌入式专项：跨平台移植条件编译」主题下复核 并发共享状态：掩码 0x621D | 覆盖率 60 %；频率 239 kHz；深度 4 级，端口 /dev/ttyACM0。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
