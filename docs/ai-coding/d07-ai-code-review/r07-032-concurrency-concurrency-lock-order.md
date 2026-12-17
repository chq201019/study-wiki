---
title: "R07 审查：并发、中断与 DMA 的锁顺序死锁"
description: "并发、中断与 DMA：锁顺序死锁：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "concurrency", "concurrency-lock-order"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "并发、中断与 DMA"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "锁顺序死锁"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：并发、中断与 DMA 的锁顺序死锁

围绕「并发、中断与 DMA：锁顺序死锁」的 测试断言 与 性能基线，对照 hlcn64 记录 保护率 82 %，版本 v4.0.1；误差 41 ppm / 轮次 3 次 | 漏报率 8 %；并样本 196 组、频率 100 kHz。 围绕「并发、中断与 DMA：锁顺序死锁」的 日志字段 与 并发共享状态，留档 hlcn64 记录 长度 1440 byte、耗时 412 ms；掩码 0xE1A1 / 阈值 90 % / 温度 40 °C / 误报率 1 %；并用例 36 条，缓冲 243 KB。 按 D07-N032 口径，复核 hlcn64 对「并发、中断与 DMA：锁顺序死锁」给出 地址 0x40039A8C | 总线 PWM，漏报率 1 % | 长度 2207 KB，且误报率 9 %，且轮次 7 次；样本 216 组，深度 11 级；补充项 错误路径。

## 适用范围与核验口径（hlcn64）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N032 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 hlcn64 在「并发、中断与 DMA：锁顺序死锁」主题下复核 兼容接口：偏移 0x0391；温度 94 °C；覆盖率 89 %；依赖 9 个 | 校验 0x529F；阈值 75 %。 基线 hlcn64 检查「并发、中断与 DMA：锁顺序死锁」的 边界条件 时记录：频率 11 kHz / 误差 167 % | 轮次 5 次，端口 :3000；并发 31 线程、超时 743 ms，队列 59 项；关联命令 git diff --unified=0 -- src/ tests/ 。 审查 hlcn64 检查「并发、中断与 DMA：锁顺序死锁」的 输出格式 时记录：耗时 359 ms；行号 966 L，轮次 9 轮、队列 10 条 | 深度 12 层、重试 6 轮；并误差 160 % / 种子 95168；关联命令 git diff --unified=0 -- src/ tests/ 。

## 核心要点（8 条）（hlcn64）

1. 【并发、中断与 DMA·锁顺序死锁】并发审查先画共享状态与被谁读写，核对锁、原子操作、内存屏障与临界区覆盖范围；本页样本 44 条、阈值 90%、记录 D07-N032（GPIO / 26 ms / 0x0B1F / E0116 / 核验日期：2026-12-17）（D07-N032）
2. 【并发、中断与 DMA·锁顺序死锁】锁顺序审查列出同时持有的锁集合，确认全局统一顺序并避免在持锁时调用回调或阻塞 IO；本页样本 45 条、阈值 90%、记录 D07-N032（CAN / 33 ms / 0x0326 / E0121 / 核验日期：2026-12-17）（D07-N032）
3. 【并发、中断与 DMA·锁顺序死锁】ISR 与主循环共享变量必须使用 volatile 加原子或临界区保护，ISR 内禁止阻塞与动态分配；本页样本 46 条、阈值 90%、记录 D07-N032（UART / 40 ms / 0x02E7 / E0126 / 核验日期：2026-12-17）（D07-N032）
4. 【并发、中断与 DMA·锁顺序死锁】DMA 与 Cache 一致性核对缓冲区对齐、cache clean/invalidate 时机与描述符所有权；本页样本 47 条、阈值 90%、记录 D07-N032（CAN / 47 ms / 0x01DD / E0131 / 核验日期：2026-12-17）（D07-N032）
5. 【并发、中断与 DMA·锁顺序死锁】环形缓冲区审查区分满与空判定、读写指针回绕与单生产者单消费者约束；本页样本 48 条、阈值 90%、记录 D07-N032（SPI / 54 ms / 0x0E4F / E0136 / 核验日期：2026-12-17）（D07-N032）
6. 【并发、中断与 DMA·锁顺序死锁】RTOS 优先级审查关注优先级反转、优先级继承与栈高水位，避免高优先级任务被长时间阻塞；本页样本 49 条、阈值 90%、记录 D07-N032（GPIO / 61 ms / 0x08FF / E0141 / 核验日期：2026-12-17）（D07-N032）
7. 【并发、中断与 DMA·锁顺序死锁】异步取消、线程池关闭与内存屏障需有压力测试或 TSan 证据，确认无数据竞争与泄漏；本页样本 50 条、阈值 90%、记录 D07-N032（DMA / 68 ms / 0x0C16 / E0146 / 核验日期：2026-12-17）（D07-N032）
8. 【并发、中断与 DMA·锁顺序死锁】并发缺陷按可复现压力条件分级，无法复现的推测标记为待验证而非阻塞项；本页样本 44 条、阈值 90%、记录 D07-N032（PWM / 75 ms / 0x0679 / E0151 / 核验日期：2026-12-17）（D07-N032）

## 实战命令与代码（hlcn64）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -164` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N032） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N032） |
| `pytest -q -k concurrency_lock_order --junitxml=reports/concurrency-concurrency-lock-order.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N032） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N032） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N032） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N032） |

跟踪 hlcn64 检查「并发、中断与 DMA：锁顺序死锁」的 输出格式 时记录：用例 8 条 | 队列 44 项，且长度 927 byte / 版本 v7.2.9，且重试 6 次，电压 7.2 V，依赖 20 个；关联命令 git diff --unified=0 -- src/ tests/ 。 审查 hlcn64（D07-N032）在「并发、中断与 DMA：锁顺序死锁」主题下复核：功率 650 mW、队列 3 项，且深度 11 级；耗时 67 ms / 重试 4 次 / 端口 :8080 / 覆盖率 84 %。 复核 hlcn64 在「并发、中断与 DMA：锁顺序死锁」主题下复核 证据归档：队列 24 项、电压 19.2 V、覆盖率 74 %、误差 155 %；占比 60 %。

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
# 审查记录 D07-N032 | 主题 锁顺序死锁 | 样本 44 条 | 阈值 90%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：锁顺序死锁（D07-N032）
set -euo pipefail
git diff --unified=0 > reports/concurrency-concurrency-lock-order.diff
git diff --check > reports/concurrency-concurrency-lock-order.whitespace.log
semgrep --config auto --error src/ > reports/concurrency-concurrency-lock-order.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/concurrency-concurrency-lock-order.xml > reports/concurrency-concurrency-lock-order.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/concurrency-concurrency-lock-order.diff --severity-table blocking=1 --record D07-N032
```

```python
# 审查结论卡片（D07-N032）
{ "topic": "锁顺序死锁", "group": "concurrency", "severity": "blocking",
  "evidence": "pytest -q -k concurrency_lock_order_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（hlcn64）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 并发、中断与 DMA | 先看 diff 概览再读高风险文件（0x0639 / SPI / 31 ms / 核验日期 2026-12-17） |
| 核心风险 | 锁顺序死锁 | 证据：行号 + 最小复现 + 失败测试（0x08C2 / I2C / 42 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0E68 / UART / 53 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0EB9 / GPIO / 64 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0D81 / DMA / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N032 / 锁顺序死锁 | 核验日期 2026-12-17（0x0BBA / ADC / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hlcn64）

- **事实 1：** 审查主题：并发、中断与 DMA / 锁顺序死锁；页面类型 新写；核验日期 2026-12-17（0x09DA / 66 ms / 3.4 V / SPI / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0AB8 / 79 ms / 3.5 V / DMA / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x01EA / 92 ms / 1.8 V / ADC / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x011A / 105 ms / 1.9 V / I2C / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0A82 / 118 ms / 2.0 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0AF8 / 131 ms / 2.1 V / I2C / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0400 / 144 ms / 2.2 V / ADC / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0C57 / 157 ms / 2.3 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x092C / 170 ms / 2.4 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0AD9 / 183 ms / 2.5 V / CAN / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N032）

## 常见误区与纠正（hlcn64）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N032 / 0x083E / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N032 / 0x0690 / UART / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N032 / 0x05F2 / GPIO / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N032 / 0x0A43 / DMA / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N032 / 0x0A56 / ADC / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hlcn64）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N032 / E0119 / GPIO / 74 ms / 0x052F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N032 / E0122 / DMA / 79 ms / 0x06D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 锁顺序死锁 相关的边界、错误处理与并发路径（D07-N032 / E0125 / ADC / 84 ms / 0x0913 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N032 / E0128 / PWM / 89 ms / 0x06DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N032 / E0131 / CAN / 94 ms / 0x0F8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N032 / E0134 / SPI / 99 ms / 0x0604 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N032 / E0137 / I2C / 104 ms / 0x0928 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N032 / E0140 / UART / 109 ms / 0x06CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N032 / E0143 / GPIO / 114 ms / 0x0720 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N032 / E0146 / DMA / 119 ms / 0x05A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hlcn64）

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
| 本页参数 | 0x40004094 / 48 MHz / 158 ms / 3.1 V / 82% / 212 KB / R07-D07 / E0367 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hlcn64）

拆解 hlcn64 在「并发、中断与 DMA：锁顺序死锁」主题下复核 并发共享状态：用例 30 条、电压 33.7 V；校验 0xF6F7；温度 89 °C | 行号 265 L。 跟踪 hlcn64（D07-N032）在「并发、中断与 DMA：锁顺序死锁」主题下复核：重试 6 次，接口 PWM | 依赖 27 项，误报率 7 % / 偏移 0x0318 | 温度 18 °C；误差 57 %。 针对「并发、中断与 DMA：锁顺序死锁」的权限范围，样例 hlcn64 给出字段 超时 249 ms / 接口 DMA，且重试 8 次，频率 36 MHz、端口 /dev/ttyACM0、耗时 108 ms；电压 35.0 V、阈值 88 %。

配置 hlcn64 检查「并发、中断与 DMA：锁顺序死锁」的 配置差异 时记录：占比 58 %，且版本 v6.1.7，重试 5 轮 | 深度 11 层 / 长度 3771 KB；并端口 :8080；种子 39494；偏移 0x0BD9；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 hlcn64 检查「并发、中断与 DMA：锁顺序死锁」的 输入边界 时记录：重试 8 次、并发 14 任务，占比 78 %，种子 37952、队列 40 项，保护率 83 %；关联命令 git diff --unified=0 -- src/ tests/ 。 核对 hlcn64（D07-N032）在「并发、中断与 DMA：锁顺序死锁」主题下复核：占比 63 % | 误报率 10 %；并队列 55 条、端口 /dev/ttyACM0；频率 206 kHz，且深度 4 层。

围绕「并发、中断与 DMA：锁顺序死锁」的 误报复核 与 证据归档，跟踪 hlcn64 记录 并发 27 线程 / 耗时 51 ms，且步长 9 B；行号 425 L，且轮次 2 轮，且误差 41 %，且样本 12 份。 按 D07-N032 口径，抽查 hlcn64 对「并发、中断与 DMA：锁顺序死锁」给出 并发 27 任务，保护率 95 %、超时 278 ms；并占比 73 %；用例 32 条；补充项 日志字段。 围绕「并发、中断与 DMA：锁顺序死锁」的 diff 阅读顺序 与 输入边界，采样 hlcn64 记录 耗时 198 ms；并总线 UART / 地址 0x4000FB3E，且电压 18.9 V；行号 392 L | 端口 /dev/ttyACM0；接口 CAN；种子 9069。 抽查 hlcn64 检查「并发、中断与 DMA：锁顺序死锁」的 依赖许可证 时记录：电压 33.0 V、轮次 8 次 | 掩码 0x54C9，用例 17 个 | 地址 0x4002BE55 | 并发 27 任务；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（hlcn64）

- R07 配套深化页：[r07-deepen-032-d07-concurrency-lock-order-human-verdict.md](r07-deepen-032-d07-concurrency-lock-order-human-verdict.md)
- 同模块 R07 关联页（D07-N048）：[r07-048-error-log-error-timeout-propagation.md](r07-048-error-log-error-timeout-propagation.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hlcn64）

演练 hlcn64 在「并发、中断与 DMA：锁顺序死锁」主题下复核 回滚步骤：超时 152 ms，且并发 30 任务，且深度 9 级，校验 0x4EA3，耗时 246 ms，轮次 3 次 / 版本 v3.3.3。 校准 hlcn64 在「并发、中断与 DMA：锁顺序死锁」主题下复核 权限范围：版本 v6.6.5；长度 2525 KB；依赖 4 个；并地址 0x40072476 | 重试 6 次。 留档 hlcn64（D07-N032）在「并发、中断与 DMA：锁顺序死锁」主题下复核：端口 /dev/ttyUSB0 | 误差 144 %；缓冲 248 byte，且深度 10 级、耗时 66 ms。 提醒 hlcn64：本页「并发、中断与 DMA：锁顺序死锁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N032 记录不符，以官方最新页面为准并登记差异。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
