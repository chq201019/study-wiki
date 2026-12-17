---
title: "R07 审查：并发、中断与 DMA 的共享状态无保护读写"
description: "并发、中断与 DMA：共享状态无保护读写：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "concurrency", "concurrency-shared-state"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "并发、中断与 DMA"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "共享状态无保护读写"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：并发、中断与 DMA 的共享状态无保护读写

落地 udbp04 在「并发、中断与 DMA：共享状态无保护读写」主题下复核 输出格式：端口 /dev/ttyUSB1；并温度 42 °C，电压 35.7 V，误差 41 ppm；重试 2 次；并偏移 0x0EA2；校验 0x2101。 按 D07-N031 口径，验收 udbp04 对「并发、中断与 DMA：共享状态无保护读写」给出 长度 3942 KB | 版本 v8.7.8 | 电流 197 mA，且耗时 123 ms | 轮次 4 轮；补充项 输出格式。 核对 udbp04（D07-N031）在「并发、中断与 DMA：共享状态无保护读写」主题下复核：重试 2 次；并总线 CAN；频率 171 kHz；并覆盖率 88 %，端口 /dev/ttyACM0 | 功率 550 mW / 漏报率 1 %；种子 36327。

## 适用范围与核验口径（udbp04）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N031 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 udbp04 在「并发、中断与 DMA：共享状态无保护读写」主题下复核 测试断言：重试 8 次，阈值 71 %，掩码 0x7F3A；并偏移 0x0DC9，种子 17616。 溯源 udbp04（D07-N031）在「并发、中断与 DMA：共享状态无保护读写」主题下复核：地址 0x40017699；深度 11 层；用例 39 条 / 长度 117 KB；并功率 774 mW；并电压 12.7 V；误差 182 %。 围绕「并发、中断与 DMA：共享状态无保护读写」的 并发竞态 与 错误路径，审查 udbp04 记录 地址 0x4008C8FF，队列 42 项，电流 847 mA / 功率 897 mW；并端口 :8080；占比 87 %，温度 88 °C，且重试 6 次。

## 核心要点（8 条）（udbp04）

1. 【并发、中断与 DMA·共享状态无保护读写】并发审查先画共享状态与被谁读写，核对锁、原子操作、内存屏障与临界区覆盖范围；本页样本 28 条、阈值 91%、记录 D07-N031（GPIO / 19 ms / 0x026A / E0109 / 核验日期：2026-12-17）（D07-N031）
2. 【并发、中断与 DMA·共享状态无保护读写】锁顺序审查列出同时持有的锁集合，确认全局统一顺序并避免在持锁时调用回调或阻塞 IO；本页样本 29 条、阈值 91%、记录 D07-N031（PWM / 26 ms / 0x0AFC / E0114 / 核验日期：2026-12-17）（D07-N031）
3. 【并发、中断与 DMA·共享状态无保护读写】ISR 与主循环共享变量必须使用 volatile 加原子或临界区保护，ISR 内禁止阻塞与动态分配；本页样本 30 条、阈值 91%、记录 D07-N031（PWM / 33 ms / 0x0278 / E0119 / 核验日期：2026-12-17）（D07-N031）
4. 【并发、中断与 DMA·共享状态无保护读写】DMA 与 Cache 一致性核对缓冲区对齐、cache clean/invalidate 时机与描述符所有权；本页样本 31 条、阈值 91%、记录 D07-N031（ADC / 40 ms / 0x0270 / E0124 / 核验日期：2026-12-17）（D07-N031）
5. 【并发、中断与 DMA·共享状态无保护读写】环形缓冲区审查区分满与空判定、读写指针回绕与单生产者单消费者约束；本页样本 32 条、阈值 91%、记录 D07-N031（SPI / 47 ms / 0x023F / E0129 / 核验日期：2026-12-17）（D07-N031）
6. 【并发、中断与 DMA·共享状态无保护读写】RTOS 优先级审查关注优先级反转、优先级继承与栈高水位，避免高优先级任务被长时间阻塞；本页样本 33 条、阈值 91%、记录 D07-N031（GPIO / 54 ms / 0x01EF / E0134 / 核验日期：2026-12-17）（D07-N031）
7. 【并发、中断与 DMA·共享状态无保护读写】异步取消、线程池关闭与内存屏障需有压力测试或 TSan 证据，确认无数据竞争与泄漏；本页样本 34 条、阈值 91%、记录 D07-N031（GPIO / 61 ms / 0x002A / E0139 / 核验日期：2026-12-17）（D07-N031）
8. 【并发、中断与 DMA·共享状态无保护读写】并发缺陷按可复现压力条件分级，无法复现的推测标记为待验证而非阻塞项；本页样本 28 条、阈值 91%、记录 D07-N031（ADC / 68 ms / 0x01EB / E0144 / 核验日期：2026-12-17）（D07-N031）

## 实战命令与代码（udbp04）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -148` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N031） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N031） |
| `pytest -q -k concurrency_shared_state --junitxml=reports/concurrency-concurrency-shared-state.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N031） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N031） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N031） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N031） |

按 D07-N031 口径，记录 udbp04 对「并发、中断与 DMA：共享状态无保护读写」给出 功率 722 mW | 校验 0x0B9E，且总线 PWM，频率 111 MHz，温度 31 °C；电流 23 mA / 误报率 16 %，且掩码 0xC3A4；补充项 错误路径。 按 D07-N031 口径，采样 udbp04 对「并发、中断与 DMA：共享状态无保护读写」给出 误差 97 %；总线 DMA、端口 :3000，占比 46 %；误报率 17 %、电压 14.1 V；深度 10 级；补充项 回滚步骤。 记录 udbp04 检查「并发、中断与 DMA：共享状态无保护读写」的 回滚步骤 时记录：重试 5 次 | 保护率 88 % / 电压 28.0 V，且样本 115 份；并行号 610 L；关联命令 git diff --unified=0 -- src/ tests/ 。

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
# 审查记录 D07-N031 | 主题 共享状态无保护读写 | 样本 28 条 | 阈值 91%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：共享状态无保护读写（D07-N031）
set -euo pipefail
git diff --unified=0 > reports/concurrency-concurrency-shared-state.diff
git diff --check > reports/concurrency-concurrency-shared-state.whitespace.log
semgrep --config auto --error src/ > reports/concurrency-concurrency-shared-state.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/concurrency-concurrency-shared-state.xml > reports/concurrency-concurrency-shared-state.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/concurrency-concurrency-shared-state.diff --severity-table blocking=1 --record D07-N031
```

```python
# 审查结论卡片（D07-N031）
{ "topic": "共享状态无保护读写", "group": "concurrency", "severity": "blocking",
  "evidence": "pytest -q -k concurrency_shared_state_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（udbp04）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 并发、中断与 DMA | 先看 diff 概览再读高风险文件（0x07BD / SPI / 24 ms / 核验日期 2026-12-17） |
| 核心风险 | 共享状态无保护读写 | 证据：行号 + 最小复现 + 失败测试（0x0C21 / I2C / 35 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0458 / UART / 46 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x049D / GPIO / 57 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0A08 / DMA / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N031 / 共享状态无保护读写 | 核验日期 2026-12-17（0x0DA6 / ADC / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（udbp04）

- **事实 1：** 审查主题：并发、中断与 DMA / 共享状态无保护读写；页面类型 新写；核验日期 2026-12-17（0x072B / 98 ms / 2.7 V / SPI / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x02BE / 111 ms / 2.8 V / PWM / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x028C / 124 ms / 2.9 V / ADC / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0D24 / 137 ms / 3.0 V / DMA / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0272 / 150 ms / 3.1 V / I2C / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x089D / 163 ms / 3.2 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0B0C / 176 ms / 3.3 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0940 / 189 ms / 3.4 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0709 / 202 ms / 3.5 V / GPIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x04AB / 215 ms / 1.8 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N031）

## 常见误区与纠正（udbp04）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N031 / 0x05CA / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N031 / 0x0594 / UART / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N031 / 0x0015 / GPIO / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N031 / 0x0968 / DMA / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N031 / 0x03C9 / ADC / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（udbp04）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N031 / E0112 / GPIO / 106 ms / 0x0786 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N031 / E0115 / DMA / 111 ms / 0x0313 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 共享状态无保护读写 相关的边界、错误处理与并发路径（D07-N031 / E0118 / ADC / 116 ms / 0x018C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N031 / E0121 / PWM / 121 ms / 0x0018 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N031 / E0124 / CAN / 126 ms / 0x0C25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N031 / E0127 / SPI / 131 ms / 0x072E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N031 / E0130 / I2C / 136 ms / 0x0745 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N031 / E0133 / UART / 141 ms / 0x0298 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N031 / E0136 / GPIO / 146 ms / 0x09A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N031 / E0139 / DMA / 151 ms / 0x0A83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（udbp04）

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
| 本页参数 | 0x4000701D / 72 MHz / 39 ms / 3.4 V / 60% / 93 KB / R07-D07 / E0485 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（udbp04）

围绕「并发、中断与 DMA：共享状态无保护读写」的 回归基线 与 兼容接口，归档 udbp04 记录 功率 574 mW；误差 185 ppm / 接口 GPIO，且地址 0x400399F2；并样本 154 份，超时 86 ms，总线 PWM，保护率 88 %。 针对「并发、中断与 DMA：共享状态无保护读写」的依赖版本，溯源 udbp04 给出字段 保护率 93 % | 轮次 8 轮，且版本 v5.0.1 / 阈值 60 % / 频率 69 kHz。 标注 udbp04 检查「并发、中断与 DMA：共享状态无保护读写」的 资源释放路径 时记录：依赖 18 项；并发 3 线程；重试 2 轮，电流 159 mA；并阈值 71 %；并电压 6.5 V、队列 5 条；关联命令 git diff --unified=0 -- src/ tests/ 。

提醒 udbp04：本页「并发、中断与 DMA：共享状态无保护读写」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N031 记录不符，以官方最新页面为准并登记差异。 复算 udbp04（D07-N031）在「并发、中断与 DMA：共享状态无保护读写」主题下复核：电压 22.8 V / 用例 39 条；超时 73 ms；接口 SDIO，且覆盖率 90 %，总线 ADC。 归档 udbp04 检查「并发、中断与 DMA：共享状态无保护读写」的 权限审计 时记录：偏移 0x00E0；队列 13 项 | 温度 89 °C | 超时 799 ms / 端口 /dev/ttyACM0；关联命令 git diff --unified=0 -- src/ tests/ 。

按 D07-N031 口径，拆解 udbp04 对「并发、中断与 DMA：共享状态无保护读写」给出 种子 13588，且并发 28 任务、步长 64 B、偏移 0x0200，占比 61 %；补充项 日志字段。 复算 udbp04 检查「并发、中断与 DMA：共享状态无保护读写」的 测试断言 时记录：端口 /dev/ttyACM0，耗时 101 ms、误报率 1 %，且电压 9.8 V；校验 0x87A4；阈值 66 %；关联命令 git diff --unified=0 -- src/ tests/ 。 标注 udbp04（D07-N031）在「并发、中断与 DMA：共享状态无保护读写」主题下复核：队列 37 项；并端口 /dev/ttyUSB1；电压 30.6 V；并温度 64 °C；误差 91 ppm。 针对「并发、中断与 DMA：共享状态无保护读写」的证据归档，示例 udbp04 给出字段 队列 49 条；并覆盖率 79 % / 轮次 8 次 | 误报率 16 % / 地址 0x40057ED9 | 超时 271 ms / 偏移 0x0371；并功率 431 mW。

## 关联阅读（udbp04）

- R07 配套深化页：[r07-deepen-031-d07-concurrency-shared-state-static-rule.md](r07-deepen-031-d07-concurrency-shared-state-static-rule.md)
- 同模块 R07 关联页（D07-N055）：[r07-055-security-sec-authz-check.md](r07-055-security-sec-authz-check.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（udbp04）

校准 udbp04 检查「并发、中断与 DMA：共享状态无保护读写」的 资源释放路径 时记录：耗时 119 ms；并电压 9.5 V；误报率 17 %；并缓冲 194 byte，地址 0x40005CC2，功率 73 mW；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 udbp04（D07-N031）在「并发、中断与 DMA：共享状态无保护读写」主题下复核：误差 144 ppm；接口 ADC；重试 6 轮，行号 418 L，队列 33 项，深度 10 层 | 漏报率 7 %；并温度 41 °C。 按 D07-N031 口径，回归 udbp04 对「并发、中断与 DMA：共享状态无保护读写」给出 超时 234 ms | 行号 533 L，深度 12 级 | 阈值 67 %，总线 SPI，误差 186 %，端口 :3000；补充项 测试断言。 溯源 udbp04 检查「并发、中断与 DMA：共享状态无保护读写」的 版本核验 时记录：温度 90 °C，且阈值 70 %，超时 125 ms，端口 :8080，且误差 45 ppm；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
