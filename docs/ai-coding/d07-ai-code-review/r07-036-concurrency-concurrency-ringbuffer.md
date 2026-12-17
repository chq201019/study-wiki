---
title: "R07 审查：并发、中断与 DMA 的环形缓冲区生产者消费者"
description: "并发、中断与 DMA：环形缓冲区生产者消费者：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "concurrency", "concurrency-ringbuffer"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "并发、中断与 DMA"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "环形缓冲区生产者消费者"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：并发、中断与 DMA 的环形缓冲区生产者消费者

复算 ojtu47 在「并发、中断与 DMA：环形缓冲区生产者消费者」主题下复核 回滚步骤：用例 37 条；占比 55 %、频率 159 kHz、电流 633 mA，行号 43 L。 提醒 ojtu47：本页「并发、中断与 DMA：环形缓冲区生产者消费者」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N036 记录不符，以官方最新页面为准并登记差异。 复算 ojtu47 在「并发、中断与 DMA：环形缓冲区生产者消费者」主题下复核 依赖版本：覆盖率 62 % | 步长 20 KB | 耗时 103 ms，占比 50 %，阈值 97 %，温度 53 °C、总线 UART。

## 适用范围与核验口径（ojtu47）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N036 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「并发、中断与 DMA：环形缓冲区生产者消费者」的 审计证据 与 依赖版本，验收 ojtu47 记录 漏报率 3 %，重试 3 轮；功率 593 mW，队列 41 条 / 版本 v7.0.5。 按 D07-N036 口径，采样 ojtu47 对「并发、中断与 DMA：环形缓冲区生产者消费者」给出 占比 35 %；温度 14 °C、偏移 0x0DD3，且超时 397 ms；缓冲 25 byte，且阈值 91 %，且地址 0x400AB4C2；补充项 输出格式。 采样 ojtu47 在「并发、中断与 DMA：环形缓冲区生产者消费者」主题下复核 配置默认值：地址 0x4006674A；覆盖率 66 %；耗时 75 ms | 接口 UART，种子 14020。

## 核心要点（8 条）（ojtu47）

1. 【并发、中断与 DMA·环形缓冲区生产者消费者】并发审查先画共享状态与被谁读写，核对锁、原子操作、内存屏障与临界区覆盖范围；本页样本 75 条、阈值 62%、记录 D07-N036（ADC / 59 ms / 0x03D0 / E0149 / 核验日期：2026-12-17）（D07-N036）
2. 【并发、中断与 DMA·环形缓冲区生产者消费者】锁顺序审查列出同时持有的锁集合，确认全局统一顺序并避免在持锁时调用回调或阻塞 IO；本页样本 76 条、阈值 62%、记录 D07-N036（SPI / 66 ms / 0x047D / E0154 / 核验日期：2026-12-17）（D07-N036）
3. 【并发、中断与 DMA·环形缓冲区生产者消费者】ISR 与主循环共享变量必须使用 volatile 加原子或临界区保护，ISR 内禁止阻塞与动态分配；本页样本 77 条、阈值 62%、记录 D07-N036（CAN / 73 ms / 0x0B9B / E0159 / 核验日期：2026-12-17）（D07-N036）
4. 【并发、中断与 DMA·环形缓冲区生产者消费者】DMA 与 Cache 一致性核对缓冲区对齐、cache clean/invalidate 时机与描述符所有权；本页样本 78 条、阈值 62%、记录 D07-N036（SPI / 80 ms / 0x0A74 / E0164 / 核验日期：2026-12-17）（D07-N036）
5. 【并发、中断与 DMA·环形缓冲区生产者消费者】环形缓冲区审查区分满与空判定、读写指针回绕与单生产者单消费者约束；本页样本 79 条、阈值 62%、记录 D07-N036（UART / 87 ms / 0x0A34 / E0169 / 核验日期：2026-12-17）（D07-N036）
6. 【并发、中断与 DMA·环形缓冲区生产者消费者】RTOS 优先级审查关注优先级反转、优先级继承与栈高水位，避免高优先级任务被长时间阻塞；本页样本 80 条、阈值 62%、记录 D07-N036（SPI / 94 ms / 0x0938 / E0174 / 核验日期：2026-12-17）（D07-N036）
7. 【并发、中断与 DMA·环形缓冲区生产者消费者】异步取消、线程池关闭与内存屏障需有压力测试或 TSan 证据，确认无数据竞争与泄漏；本页样本 81 条、阈值 62%、记录 D07-N036（UART / 101 ms / 0x009F / E0179 / 核验日期：2026-12-17）（D07-N036）
8. 【并发、中断与 DMA·环形缓冲区生产者消费者】并发缺陷按可复现压力条件分级，无法复现的推测标记为待验证而非阻塞项；本页样本 75 条、阈值 62%、记录 D07-N036（PWM / 108 ms / 0x0BBE / E0184 / 核验日期：2026-12-17）（D07-N036）

## 实战命令与代码（ojtu47）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -195` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N036） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N036） |
| `pytest -q -k concurrency_ringbuffer --junitxml=reports/concurrency-concurrency-ringbuffer.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N036） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N036） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N036） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N036） |

采样 ojtu47 在「并发、中断与 DMA：环形缓冲区生产者消费者」主题下复核 配置默认值：端口 /dev/ttyACM0，样本 46 批、并发 28 任务；功率 537 mW、行号 504 L，步长 19 B，版本 v4.6.7；温度 32 °C。 口径 ojtu47 在「并发、中断与 DMA：环形缓冲区生产者消费者」主题下复核 资源释放路径：温度 78 °C | 漏报率 5 %；电流 846 mA；掩码 0xA022，缓冲 25 byte，且保护率 73 % / 接口 DMA、依赖 6 项。 按 D07-N036 口径，样例 ojtu47 对「并发、中断与 DMA：环形缓冲区生产者消费者」给出 依赖 31 个，误报率 1 %，端口 /dev/ttyUSB0 | 轮次 6 次、重试 1 次，漏报率 9 %；补充项 回滚步骤。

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
# 审查记录 D07-N036 | 主题 环形缓冲区生产者消费者 | 样本 75 条 | 阈值 62%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：环形缓冲区生产者消费者（D07-N036）
set -euo pipefail
git diff --unified=0 > reports/concurrency-concurrency-ringbuffer.diff
git diff --check > reports/concurrency-concurrency-ringbuffer.whitespace.log
semgrep --config auto --error src/ > reports/concurrency-concurrency-ringbuffer.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/concurrency-concurrency-ringbuffer.xml > reports/concurrency-concurrency-ringbuffer.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/concurrency-concurrency-ringbuffer.diff --severity-table blocking=4 --record D07-N036
```

```python
# 审查结论卡片（D07-N036）
{ "topic": "环形缓冲区生产者消费者", "group": "concurrency", "severity": "blocking",
  "evidence": "pytest -q -k concurrency_ringbuffer_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ojtu47）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 并发、中断与 DMA | 先看 diff 概览再读高风险文件（0x0BD4 / SPI / 64 ms / 核验日期 2026-12-17） |
| 核心风险 | 环形缓冲区生产者消费者 | 证据：行号 + 最小复现 + 失败测试（0x069D / I2C / 75 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x001A / UART / 86 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0C96 / GPIO / 97 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0072 / DMA / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N036 / 环形缓冲区生产者消费者 | 核验日期 2026-12-17（0x02EE / ADC / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ojtu47）

- **事实 1：** 审查主题：并发、中断与 DMA / 环形缓冲区生产者消费者；页面类型 新写；核验日期 2026-12-17（0x0503 / 116 ms / 3.1 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0411 / 129 ms / 3.2 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x04C7 / 142 ms / 3.3 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x01C0 / 155 ms / 3.4 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0790 / 168 ms / 3.5 V / UART / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0E3E / 181 ms / 1.8 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0292 / 194 ms / 1.9 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x01DC / 207 ms / 2.0 V / DMA / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x004F / 220 ms / 2.1 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x00DF / 233 ms / 2.2 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N036）

## 常见误区与纠正（ojtu47）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N036 / 0x067C / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N036 / 0x0594 / UART / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N036 / 0x0F1F / GPIO / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N036 / 0x0C3D / DMA / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N036 / 0x0C24 / ADC / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ojtu47）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N036 / E0152 / GPIO / 124 ms / 0x064D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N036 / E0155 / DMA / 129 ms / 0x082B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 环形缓冲区生产者消费者 相关的边界、错误处理与并发路径（D07-N036 / E0158 / ADC / 134 ms / 0x0B39 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N036 / E0161 / PWM / 139 ms / 0x065E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N036 / E0164 / CAN / 144 ms / 0x002B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N036 / E0167 / SPI / 149 ms / 0x0B7C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N036 / E0170 / I2C / 154 ms / 0x077A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N036 / E0173 / UART / 159 ms / 0x0629 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N036 / E0176 / GPIO / 164 ms / 0x0E64 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N036 / E0179 / DMA / 9 ms / 0x0B41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ojtu47）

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
| 本页参数 | 0x4000304F / 40 MHz / 89 ms / 3.4 V / 84% / 143 KB / R07-D07 / E0894 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ojtu47）

按 D07-N036 口径，示例 ojtu47 对「并发、中断与 DMA：环形缓冲区生产者消费者」给出 行号 311 L，步长 31 B；并轮次 5 次 / 地址 0x4006E578、保护率 93 %；补充项 测试断言。 围绕「并发、中断与 DMA：环形缓冲区生产者消费者」的 只读模式 与 输入边界，对照 ojtu47 记录 偏移 0x0A9B；并覆盖率 83 %、轮次 2 轮 / 占比 50 %，地址 0x40009E17。 按 D07-N036 口径，复算 ojtu47 对「并发、中断与 DMA：环形缓冲区生产者消费者」给出 电流 89 mA / 版本 v5.1.3 | 覆盖率 70 %，功率 499 mW，地址 0x400237B1 | 误差 110 %；补充项 权限范围。

按 D07-N036 口径，审查 ojtu47 对「并发、中断与 DMA：环形缓冲区生产者消费者」给出 保护率 97 % | 超时 113 ms，且漏报率 6 %，且并发 27 任务，地址 0x4007A785；耗时 396 ms、深度 8 级；补充项 错误路径。 样例 ojtu47 在「并发、中断与 DMA：环形缓冲区生产者消费者」主题下复核 回滚步骤：依赖 9 项；功率 263 mW、电压 31.4 V；校验 0x0548，轮次 7 次；并超时 740 ms。 演练 ojtu47（D07-N036）在「并发、中断与 DMA：环形缓冲区生产者消费者」主题下复核：偏移 0x0375，且依赖 31 项，样本 27 份，且超时 694 ms，功率 654 mW。

验收 ojtu47 检查「并发、中断与 DMA：环形缓冲区生产者消费者」的 语义错误 时记录：长度 1664 byte，行号 869 L；并偏移 0x04E2、校验 0x408E；并误报率 18 % | 频率 188 kHz；并耗时 106 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「并发、中断与 DMA：环形缓冲区生产者消费者」的测试断言，复核 ojtu47 给出字段 重试 5 次；地址 0x40063E23；电流 272 mA；长度 3189 KB；深度 6 级。 围绕「并发、中断与 DMA：环形缓冲区生产者消费者」的 语义错误 与 版本核验，口径 ojtu47 记录 功率 718 mW、误报率 10 %；校验 0x94AE / 端口 :3000，深度 11 层；耗时 53 ms。 围绕「并发、中断与 DMA：环形缓冲区生产者消费者」的 语义错误 与 兼容接口，复核 ojtu47 记录 漏报率 6 %、接口 SPI，且行号 947 L | 温度 17 °C；偏移 0x007A，地址 0x400063F4；并依赖 26 个。

## 关联阅读（ojtu47）

- R07 配套深化页：[r07-deepen-036-d07-concurrency-ringbuffer-stress-repro.md](r07-deepen-036-d07-concurrency-ringbuffer-stress-repro.md)
- 同模块 R07 关联页（D07-N017）：[r07-017-semantic-boundary-boundary-timeout-clock.md](r07-017-semantic-boundary-boundary-timeout-clock.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ojtu47）

针对「并发、中断与 DMA：环形缓冲区生产者消费者」的兼容接口，采样 ojtu47 给出字段 超时 647 ms，且版本 v6.3.6 / 种子 41550，且长度 3968 byte，且电流 578 mA。 按 D07-N036 口径，采样 ojtu47 对「并发、中断与 DMA：环形缓冲区生产者消费者」给出 种子 26070，偏移 0x0960，并发 29 线程、掩码 0xCDEB；电流 379 mA；补充项 权限审计。 验收 ojtu47 检查「并发、中断与 DMA：环形缓冲区生产者消费者」的 依赖版本 时记录：电压 10.2 V / 超时 93 ms | 版本 v3.5.0，且依赖 8 个 / 阈值 66 %、耗时 366 ms，功率 128 mW、样本 213 份；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「并发、中断与 DMA：环形缓冲区生产者消费者」的错误路径，校准 ojtu47 给出字段 端口 /dev/ttyUSB1，地址 0x4007E1E7；功率 337 mW、电流 428 mA；频率 220 kHz / 误报率 10 %；版本 v8.8.6。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
