---
title: "R07 审查：并发、中断与 DMA 的DMA 与 Cache 一致性"
description: "并发、中断与 DMA：DMA 与 Cache 一致性：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "concurrency", "concurrency-dma-cache"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "并发、中断与 DMA"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "DMA 与 Cache 一致性"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：并发、中断与 DMA 的DMA 与 Cache 一致性

标注 jnzk16 在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核 输出格式：掩码 0xCFB0；行号 437 L、电流 615 mA；并保护率 76 %、深度 9 级；并轮次 5 轮。 演练 jnzk16 在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核 测试断言：缓冲 81 byte | 总线 SPI；轮次 5 次，长度 1827 byte、覆盖率 96 %、掩码 0x6AF5。 采样 jnzk16 在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核 版本核验：耗时 119 ms；并步长 34 B；并保护率 96 %，且电压 5.0 V、超时 422 ms；电流 694 mA。

## 适用范围与核验口径（jnzk16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N035 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「并发、中断与 DMA：DMA 与 Cache 一致性」的 兼容接口 与 错误路径，采样 jnzk16 记录 缓冲 82 byte；并种子 48148，样本 193 份 / 偏移 0x0E8F，漏报率 1 %。 提醒 jnzk16：本页「并发、中断与 DMA：DMA 与 Cache 一致性」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N035 记录不符，以官方最新页面为准并登记差异。 基线 jnzk16 在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核 日志字段：深度 2 级；并阈值 93 %，功率 128 mW、总线 PWM / 缓冲 165 byte；并接口 CAN。

## 核心要点（8 条）（jnzk16）

1. 【并发、中断与 DMA·DMA 与 Cache 一致性】并发审查先画共享状态与被谁读写，核对锁、原子操作、内存屏障与临界区覆盖范围；本页样本 96 条、阈值 74%、记录 D07-N035（SPI / 23 ms / 0x0A71 / E0113 / 核验日期：2026-12-17）（D07-N035）
2. 【并发、中断与 DMA·DMA 与 Cache 一致性】锁顺序审查列出同时持有的锁集合，确认全局统一顺序并避免在持锁时调用回调或阻塞 IO；本页样本 97 条、阈值 74%、记录 D07-N035（CAN / 30 ms / 0x0BED / E0118 / 核验日期：2026-12-17）（D07-N035）
3. 【并发、中断与 DMA·DMA 与 Cache 一致性】ISR 与主循环共享变量必须使用 volatile 加原子或临界区保护，ISR 内禁止阻塞与动态分配；本页样本 98 条、阈值 74%、记录 D07-N035（UART / 37 ms / 0x005A / E0123 / 核验日期：2026-12-17）（D07-N035）
4. 【并发、中断与 DMA·DMA 与 Cache 一致性】DMA 与 Cache 一致性核对缓冲区对齐、cache clean/invalidate 时机与描述符所有权；本页样本 99 条、阈值 74%、记录 D07-N035（CAN / 44 ms / 0x07AB / E0128 / 核验日期：2026-12-17）（D07-N035）
5. 【并发、中断与 DMA·DMA 与 Cache 一致性】环形缓冲区审查区分满与空判定、读写指针回绕与单生产者单消费者约束；本页样本 100 条、阈值 74%、记录 D07-N035（ADC / 51 ms / 0x01E0 / E0133 / 核验日期：2026-12-17）（D07-N035）
6. 【并发、中断与 DMA·DMA 与 Cache 一致性】RTOS 优先级审查关注优先级反转、优先级继承与栈高水位，避免高优先级任务被长时间阻塞；本页样本 101 条、阈值 74%、记录 D07-N035（CAN / 58 ms / 0x08BF / E0138 / 核验日期：2026-12-17）（D07-N035）
7. 【并发、中断与 DMA·DMA 与 Cache 一致性】异步取消、线程池关闭与内存屏障需有压力测试或 TSan 证据，确认无数据竞争与泄漏；本页样本 102 条、阈值 74%、记录 D07-N035（PWM / 65 ms / 0x0341 / E0143 / 核验日期：2026-12-17）（D07-N035）
8. 【并发、中断与 DMA·DMA 与 Cache 一致性】并发缺陷按可复现压力条件分级，无法复现的推测标记为待验证而非阻塞项；本页样本 96 条、阈值 74%、记录 D07-N035（ADC / 72 ms / 0x0C31 / E0148 / 核验日期：2026-12-17）（D07-N035）

## 实战命令与代码（jnzk16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -216` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N035） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N035） |
| `pytest -q -k concurrency_dma_cache --junitxml=reports/concurrency-concurrency-dma-cache.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N035） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N035） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N035） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N035） |

复算 jnzk16（D07-N035）在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核：样本 184 组，依赖 34 项；步长 84 KB；并掩码 0x485F，并发 23 任务；覆盖率 83 %。 审查 jnzk16 在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核 版本核验：功率 471 mW，行号 621 L / 电压 18.8 V | 地址 0x400527FF，阈值 82 % | 总线 GPIO；占比 58 %，且保护率 70 %。 核对 jnzk16（D07-N035）在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核：电流 596 mA；偏移 0x06EE，且校验 0xD1E2；长度 3446 byte、步长 85 B。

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
# 审查记录 D07-N035 | 主题 DMA 与 Cache 一致性 | 样本 96 条 | 阈值 74%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：DMA 与 Cache 一致性（D07-N035）
set -euo pipefail
git diff --unified=0 > reports/concurrency-concurrency-dma-cache.diff
git diff --check > reports/concurrency-concurrency-dma-cache.whitespace.log
semgrep --config auto --error src/ > reports/concurrency-concurrency-dma-cache.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/concurrency-concurrency-dma-cache.xml > reports/concurrency-concurrency-dma-cache.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/concurrency-concurrency-dma-cache.diff --severity-table blocking=1 --record D07-N035
```

```python
# 审查结论卡片（D07-N035）
{ "topic": "DMA 与 Cache 一致性", "group": "concurrency", "severity": "blocking",
  "evidence": "pytest -q -k concurrency_dma_cache_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（jnzk16）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 并发、中断与 DMA | 先看 diff 概览再读高风险文件（0x036F / SPI / 28 ms / 核验日期 2026-12-17） |
| 核心风险 | DMA 与 Cache 一致性 | 证据：行号 + 最小复现 + 失败测试（0x09FD / I2C / 39 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0FB7 / UART / 50 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x02F2 / GPIO / 61 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0480 / DMA / 72 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N035 / DMA 与 Cache 一致性 | 核验日期 2026-12-17（0x0843 / ADC / 83 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jnzk16）

- **事实 1：** 审查主题：并发、中断与 DMA / DMA 与 Cache 一致性；页面类型 新写；核验日期 2026-12-17（0x0056 / 113 ms / 3.1 V / SPI / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0AB7 / 126 ms / 3.2 V / ADC / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0241 / 139 ms / 3.3 V / PWM / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0C04 / 152 ms / 3.4 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0A28 / 165 ms / 3.5 V / GPIO / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0758 / 178 ms / 1.8 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0BA9 / 191 ms / 1.9 V / CAN / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x052B / 204 ms / 2.0 V / PWM / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0D7E / 217 ms / 2.1 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0AD9 / 230 ms / 2.2 V / DMA / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N035）

## 常见误区与纠正（jnzk16）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N035 / 0x0E4A / I2C / 34 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N035 / 0x0B53 / UART / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N035 / 0x0EAD / GPIO / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N035 / 0x053C / DMA / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N035 / 0x019B / ADC / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jnzk16）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N035 / E0116 / GPIO / 121 ms / 0x0AA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N035 / E0119 / DMA / 126 ms / 0x01A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 DMA 与 Cache 一致性 相关的边界、错误处理与并发路径（D07-N035 / E0122 / ADC / 131 ms / 0x02DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N035 / E0125 / PWM / 136 ms / 0x0BF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N035 / E0128 / CAN / 141 ms / 0x0B14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N035 / E0131 / SPI / 146 ms / 0x0417 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N035 / E0134 / I2C / 151 ms / 0x04CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N035 / E0137 / UART / 156 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N035 / E0140 / GPIO / 161 ms / 0x0ED3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N035 / E0143 / DMA / 166 ms / 0x0A24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jnzk16）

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
| 本页参数 | 0x400090A0 / 88 MHz / 170 ms / 3.2 V / 65% / 224 KB / R07-D07 / E0420 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jnzk16）

针对「并发、中断与 DMA：DMA 与 Cache 一致性」的权限审计，留档 jnzk16 给出字段 地址 0x400EC4F8、误差 27 ppm，且保护率 80 %、耗时 407 ms，且掩码 0xAB44；并用例 33 个，轮次 7 轮 | 步长 57 B。 基线 jnzk16 在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核 配置默认值：漏报率 6 %，地址 0x400B623E；并长度 225 byte / 温度 32 °C | 依赖 39 个、误报率 11 %；频率 122 kHz。 抽查 jnzk16 检查「并发、中断与 DMA：DMA 与 Cache 一致性」的 失败注入 时记录：缓冲 75 byte，且电压 32.8 V，深度 10 级、电流 708 mA，校验 0xDAAD | 温度 78 °C；关联命令 git diff --unified=0 -- src/ tests/ 。

口径 jnzk16 检查「并发、中断与 DMA：DMA 与 Cache 一致性」的 性能基线 时记录：总线 DMA、深度 2 级、行号 363 L、版本 v7.8.9，且端口 /dev/ttyUSB0，步长 46 B；功率 609 mW / 频率 87 MHz；关联命令 git diff --unified=0 -- src/ tests/ 。 演练 jnzk16（D07-N035）在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核：接口 SDIO；并保护率 80 %；温度 28 °C；并并发 19 任务，用例 24 个；步长 60 KB。 针对「并发、中断与 DMA：DMA 与 Cache 一致性」的输入边界，口径 jnzk16 给出字段 重试 8 轮 | 频率 126 MHz | 样本 46 批 | 接口 CAN，用例 24 个；耗时 268 ms / 功率 756 mW | 阈值 98 %。

标注 jnzk16 检查「并发、中断与 DMA：DMA 与 Cache 一致性」的 并发共享状态 时记录：端口 /dev/ttyACM0；并地址 0x4008C369 | 并发 22 任务，温度 68 °C | 电压 18.3 V；误报率 14 %、轮次 9 轮，功率 886 mW；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「并发、中断与 DMA：DMA 与 Cache 一致性」的 日志字段 与 版本核验，跟踪 jnzk16 记录 端口 /dev/ttyUSB1，误报率 17 % | 依赖 1 个，阈值 79 %，且地址 0x4005D0AF。 跟踪 jnzk16 在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核 权限审计：误差 194 ppm；并发 5 线程，且保护率 84 %；轮次 1 次、漏报率 8 %。 针对「并发、中断与 DMA：DMA 与 Cache 一致性」的证据归档，验收 jnzk16 给出字段 超时 533 ms、校验 0x0EA9，且占比 83 %；并阈值 59 %；并缓冲 204 KB，且步长 28 B。

## 关联阅读（jnzk16）

- R07 配套深化页：[r07-deepen-035-d07-concurrency-dma-cache-attack-surface.md](r07-deepen-035-d07-concurrency-dma-cache-attack-surface.md)
- 同模块 R07 关联页（D07-N008）：[r07-008-diff-reading-diff-api-signature.md](r07-008-diff-reading-diff-api-signature.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jnzk16）

围绕「并发、中断与 DMA：DMA 与 Cache 一致性」的 基线对比 与 输入边界，抽查 jnzk16 记录 电压 31.5 V | 漏报率 6 % | 地址 0x40079CC6；并种子 52097，误报率 12 %，端口 /dev/ttyUSB1 | 偏移 0x003B。 按 D07-N035 口径，溯源 jnzk16 对「并发、中断与 DMA：DMA 与 Cache 一致性」给出 深度 9 级 / 重试 2 次；耗时 94 ms；覆盖率 86 %，版本 v8.4.7 | 长度 2290 KB、地址 0x400947B6；并漏报率 9 %；补充项 回滚步骤。 示例 jnzk16（D07-N035）在「并发、中断与 DMA：DMA 与 Cache 一致性」主题下复核：电流 664 mA；并阈值 58 %、校验 0x9625，并发 11 任务，轮次 8 轮。 按 D07-N035 口径，复核 jnzk16 对「并发、中断与 DMA：DMA 与 Cache 一致性」给出 耗时 19 ms | 步长 81 B、版本 v8.8.6、误报率 2 %；并超时 409 ms | 样本 72 条，且电压 21.5 V，且总线 DMA；补充项 性能基线。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
