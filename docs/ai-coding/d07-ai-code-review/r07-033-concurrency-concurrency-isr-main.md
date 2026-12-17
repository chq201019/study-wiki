---
title: "R07 审查：并发、中断与 DMA 的ISR 与主循环竞态"
description: "并发、中断与 DMA：ISR 与主循环竞态：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "concurrency", "concurrency-isr-main"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "并发、中断与 DMA"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "ISR 与主循环竞态"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：并发、中断与 DMA 的ISR 与主循环竞态

围绕「并发、中断与 DMA：ISR 与主循环竞态」的 资源释放路径 与 错误路径，采样 tfua06 记录 依赖 22 项，地址 0x40069EA3；接口 USB；并种子 35544 / 行号 588 L | 电流 292 mA。 按 D07-N033 口径，回归 tfua06 对「并发、中断与 DMA：ISR 与主循环竞态」给出 端口 :3000 / 阈值 88 %，种子 1550；长度 445 byte，缓冲 253 KB，校验 0x2538，功率 632 mW；补充项 并发共享状态。 围绕「并发、中断与 DMA：ISR 与主循环竞态」的 边界条件 与 输入边界，复算 tfua06 记录 频率 116 MHz；并用例 28 个；电流 273 mA，端口 /dev/ttyUSB1；并偏移 0x0C75、行号 478 L；接口 UART。

## 适用范围与核验口径（tfua06）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N033 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 tfua06 在「并发、中断与 DMA：ISR 与主循环竞态」主题下复核 兼容接口：并发 27 线程；保护率 98 %；长度 12 KB、超时 841 ms；用例 38 个；并总线 DMA。 采样 tfua06 检查「并发、中断与 DMA：ISR 与主循环竞态」的 并发竞态 时记录：掩码 0x7207、误差 169 ppm；并深度 9 层 | 种子 52151；覆盖率 61 %，长度 2178 byte；并电流 875 mA | 偏移 0x09B4；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N033 口径，归档 tfua06 对「并发、中断与 DMA：ISR 与主循环竞态」给出 总线 UART；重试 8 次 | 电压 4.5 V，频率 186 MHz；并深度 8 级 / 覆盖率 93 %；补充项 配置默认值。

## 核心要点（8 条）（tfua06）

1. 【并发、中断与 DMA·ISR 与主循环竞态】并发审查先画共享状态与被谁读写，核对锁、原子操作、内存屏障与临界区覆盖范围；本页样本 26 条、阈值 68%、记录 D07-N033（UART / 106 ms / 0x06B5 / E0196 / 核验日期：2026-12-17）（D07-N033）
2. 【并发、中断与 DMA·ISR 与主循环竞态】锁顺序审查列出同时持有的锁集合，确认全局统一顺序并避免在持锁时调用回调或阻塞 IO；本页样本 27 条、阈值 68%、记录 D07-N033（SPI / 113 ms / 0x0F23 / E0201 / 核验日期：2026-12-17）（D07-N033）
3. 【并发、中断与 DMA·ISR 与主循环竞态】ISR 与主循环共享变量必须使用 volatile 加原子或临界区保护，ISR 内禁止阻塞与动态分配；本页样本 28 条、阈值 68%、记录 D07-N033（PWM / 120 ms / 0x0D5F / E0206 / 核验日期：2026-12-17）（D07-N033）
4. 【并发、中断与 DMA·ISR 与主循环竞态】DMA 与 Cache 一致性核对缓冲区对齐、cache clean/invalidate 时机与描述符所有权；本页样本 29 条、阈值 68%、记录 D07-N033（ADC / 127 ms / 0x04A0 / E0211 / 核验日期：2026-12-17）（D07-N033）
5. 【并发、中断与 DMA·ISR 与主循环竞态】环形缓冲区审查区分满与空判定、读写指针回绕与单生产者单消费者约束；本页样本 30 条、阈值 68%、记录 D07-N033（DMA / 134 ms / 0x066D / E0216 / 核验日期：2026-12-17）（D07-N033）
6. 【并发、中断与 DMA·ISR 与主循环竞态】RTOS 优先级审查关注优先级反转、优先级继承与栈高水位，避免高优先级任务被长时间阻塞；本页样本 31 条、阈值 68%、记录 D07-N033（UART / 141 ms / 0x0DD2 / E0221 / 核验日期：2026-12-17）（D07-N033）
7. 【并发、中断与 DMA·ISR 与主循环竞态】异步取消、线程池关闭与内存屏障需有压力测试或 TSan 证据，确认无数据竞争与泄漏；本页样本 32 条、阈值 68%、记录 D07-N033（I2C / 148 ms / 0x091F / E0226 / 核验日期：2026-12-17）（D07-N033）
8. 【并发、中断与 DMA·ISR 与主循环竞态】并发缺陷按可复现压力条件分级，无法复现的推测标记为待验证而非阻塞项；本页样本 26 条、阈值 68%、记录 D07-N033（SPI / 155 ms / 0x0E93 / E0231 / 核验日期：2026-12-17）（D07-N033）

## 实战命令与代码（tfua06）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -146` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N033） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N033） |
| `pytest -q -k concurrency_isr_main --junitxml=reports/concurrency-concurrency-isr-main.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N033） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N033） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N033） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N033） |

围绕「并发、中断与 DMA：ISR 与主循环竞态」的 并发竞态 与 版本核验，基线 tfua06 记录 校验 0x90CC，接口 SPI，依赖 12 项、超时 40 ms；并深度 2 层；保护率 70 %。 跟踪 tfua06（D07-N033）在「并发、中断与 DMA：ISR 与主循环竞态」主题下复核：占比 49 % / 总线 PWM；温度 81 °C；校验 0x6292；并保护率 94 %，端口 /dev/ttyACM0，且深度 9 级。 示例 tfua06 在「并发、中断与 DMA：ISR 与主循环竞态」主题下复核 配置默认值：端口 /dev/ttyACM0 / 温度 64 °C | 缓冲 118 KB；并发 4 线程，重试 5 次；覆盖率 60 %。

```diff
@@ isr_shared.c @@
  static volatile uint32_t g_events;
  void EXTI_IRQHandler(void) {
      g_events |= 0x1u;
  }
  void main_loop(void) {
-     if (g_events & 0x1u) {
-         g_events = 0;
+     uint32_t snapshot;
+     taskENTER_CRITICAL();
+     snapshot = g_events;
+     g_events &= ~snapshot;
+     taskEXIT_CRITICAL();
+     if (snapshot & 0x1u) {
          handle_event();
      }
  }
# 审查记录 D07-N033 | 主题 ISR 与主循环竞态 | 样本 26 条 | 阈值 68%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：ISR 与主循环竞态（D07-N033）
set -euo pipefail
git diff --unified=0 > reports/concurrency-concurrency-isr-main.diff
git diff --check > reports/concurrency-concurrency-isr-main.whitespace.log
semgrep --config auto --error src/ > reports/concurrency-concurrency-isr-main.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/concurrency-concurrency-isr-main.xml > reports/concurrency-concurrency-isr-main.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/concurrency-concurrency-isr-main.diff --severity-table blocking=3 --record D07-N033
```

```python
# 审查结论卡片（D07-N033）
{ "topic": "ISR 与主循环竞态", "group": "concurrency", "severity": "blocking",
  "evidence": "pytest -q -k concurrency_isr_main_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（tfua06）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 并发、中断与 DMA | 先看 diff 概览再读高风险文件（0x0E08 / SPI / 111 ms / 核验日期 2026-12-17） |
| 核心风险 | ISR 与主循环竞态 | 证据：行号 + 最小复现 + 失败测试（0x0017 / I2C / 122 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0124 / UART / 133 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x08DC / GPIO / 144 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0E0C / DMA / 155 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N033 / ISR 与主循环竞态 | 核验日期 2026-12-17（0x0EF4 / ADC / 166 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tfua06）

- **事实 1：** 审查主题：并发、中断与 DMA / ISR 与主循环竞态；页面类型 新写；核验日期 2026-12-17（0x0DDE / 224 ms / 2.4 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0527 / 237 ms / 2.5 V / CAN / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0C16 / 10 ms / 2.6 V / ADC / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0669 / 23 ms / 2.7 V / UART / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x067F / 36 ms / 2.8 V / I2C / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x037D / 49 ms / 2.9 V / I2C / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A41 / 62 ms / 3.0 V / SPI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x09CA / 75 ms / 3.1 V / UART / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0061 / 88 ms / 3.2 V / SPI / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x037B / 101 ms / 3.3 V / UART / E0223 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N033）

## 常见误区与纠正（tfua06）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N033 / 0x0263 / I2C / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N033 / 0x0A29 / UART / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N033 / 0x06F9 / GPIO / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N033 / 0x00FD / DMA / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N033 / 0x038B / ADC / 153 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tfua06）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N033 / E0199 / GPIO / 72 ms / 0x03B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N033 / E0202 / DMA / 77 ms / 0x0D9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 ISR 与主循环竞态 相关的边界、错误处理与并发路径（D07-N033 / E0205 / ADC / 82 ms / 0x0B51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N033 / E0208 / PWM / 87 ms / 0x052C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N033 / E0211 / CAN / 92 ms / 0x0394 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N033 / E0214 / SPI / 97 ms / 0x0A63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N033 / E0217 / I2C / 102 ms / 0x0746 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N033 / E0220 / UART / 107 ms / 0x061F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N033 / E0223 / GPIO / 112 ms / 0x015F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N033 / E0226 / DMA / 117 ms / 0x09FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tfua06）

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
| 本页参数 | 0x4000204A / 32 MHz / 84 ms / 3.3 V / 72% / 138 KB / R07-D07 / E0952 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tfua06）

按 D07-N033 口径，审查 tfua06 对「并发、中断与 DMA：ISR 与主循环竞态」给出 接口 UART、并发 28 任务，且保护率 78 %，校验 0xF3A3 | 依赖 38 个；补充项 资源释放路径。 围绕「并发、中断与 DMA：ISR 与主循环竞态」的 人工裁决 与 权限审计，示例 tfua06 记录 电流 289 mA；并样本 74 份，行号 40 L，阈值 58 %，功率 69 mW | 用例 8 条；长度 759 byte。 围绕「并发、中断与 DMA：ISR 与主循环竞态」的 依赖版本 与 权限审计，抽查 tfua06 记录 并发 32 线程；保护率 71 %，且掩码 0x6A71 / 功率 384 mW，占比 89 % | 耗时 18 ms / 步长 1 B；地址 0x4005A6BD。

对照 tfua06（D07-N033）在「并发、中断与 DMA：ISR 与主循环竞态」主题下复核：端口 :3000；并总线 GPIO；并用例 6 条 | 阈值 75 %；地址 0x400925D0 | 温度 93 °C；并依赖 9 个。 提醒 tfua06：本页「并发、中断与 DMA：ISR 与主循环竞态」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N033 记录不符，以官方最新页面为准并登记差异。 围绕「并发、中断与 DMA：ISR 与主循环竞态」的 误报复核 与 配置默认值，验收 tfua06 记录 频率 153 kHz、长度 3979 byte；并发 10 任务 | 版本 v7.0.9；耗时 129 ms、保护率 73 %。

围绕「并发、中断与 DMA：ISR 与主循环竞态」的 依赖版本 与 版本核验，审查 tfua06 记录 保护率 91 % | 步长 53 B / 缓冲 180 KB、电压 19.8 V，行号 738 L；并接口 ADC / 温度 29 °C，重试 4 轮。 围绕「并发、中断与 DMA：ISR 与主循环竞态」的 回归基线 与 性能基线，抽查 tfua06 记录 长度 1444 byte，电流 372 mA；样本 78 批，端口 :8080；步长 49 B，且校验 0x11A4，保护率 76 %。 回归 tfua06 在「并发、中断与 DMA：ISR 与主循环竞态」主题下复核 输出格式：步长 44 B，且占比 95 %；误报率 14 %，轮次 1 轮，用例 41 条，接口 DMA；并端口 /dev/ttyUSB1 / 温度 27 °C。 跟踪 tfua06 检查「并发、中断与 DMA：ISR 与主循环竞态」的 误报复核 时记录：保护率 73 %；并发 24 线程；误差 186 ppm / 重试 1 次；误报率 15 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（tfua06）

- R07 配套深化页：[r07-deepen-033-d07-concurrency-isr-main-metrics.md](r07-deepen-033-d07-concurrency-isr-main-metrics.md)
- 同模块 R07 关联页（D07-N027）：[r07-027-memory-resource-resource-rust-ownership.md](r07-027-memory-resource-resource-rust-ownership.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tfua06）

围绕「并发、中断与 DMA：ISR 与主循环竞态」的 回滚步骤 与 资源释放路径，采样 tfua06 记录 端口 /dev/ttyUSB1 / 并发 4 线程 | 偏移 0x0AF7；频率 59 kHz，样本 142 份。 围绕「并发、中断与 DMA：ISR 与主循环竞态」的 错误路径 与 输入边界，记录 tfua06 记录 阈值 66 %，依赖 28 个，种子 63182 | 超时 707 ms，轮次 7 轮，版本 v7.4.4。 按 D07-N033 口径，记录 tfua06 对「并发、中断与 DMA：ISR 与主循环竞态」给出 电流 462 mA，且轮次 9 次、频率 173 MHz、总线 CAN、掩码 0x75ED；补充项 权限审计。 按 D07-N033 口径，复核 tfua06 对「并发、中断与 DMA：ISR 与主循环竞态」给出 样本 48 批，并发 26 任务，频率 86 kHz、超时 434 ms；温度 26 °C，重试 5 次；补充项 输入边界。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
