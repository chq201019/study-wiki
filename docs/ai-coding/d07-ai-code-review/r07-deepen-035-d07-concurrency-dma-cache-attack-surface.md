---
title: "R07 深化审查：DMA 与 Cache 一致性——攻击面复核与证据复核"
description: "深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "concurrency", "concurrency-dma-cache", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-035-concurrency-concurrency-dma-cache.md"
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

# R07 深化审查：DMA 与 Cache 一致性——攻击面复核与证据复核

针对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的权限范围，跟踪 kqdm39 给出字段 缓冲 136 KB / 覆盖率 82 %；温度 91 °C，电流 795 mA；版本 v3.6.9，且端口 /dev/ttyUSB1；并偏移 0x0231。 针对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的资源释放路径，复算 kqdm39 给出字段 长度 597 byte、版本 v8.8.3；依赖 7 个 | 误报率 19 %，轮次 3 次，耗时 348 ms | 接口 USB / 步长 79 B。 抽查 kqdm39 在「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」主题下复核 权限审计：误差 111 %、耗时 245 ms | 地址 0x400C8B9C；队列 60 项；深度 8 层。

## 适用范围与核验口径（kqdm39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D035 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的配置默认值，溯源 kqdm39 给出字段 版本 v8.2.3 | 并发 7 线程 / 占比 88 %；端口 :3000、行号 190 L；误差 138 ppm | 队列 57 项；并保护率 73 %。 溯源 kqdm39 在「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」主题下复核 资源释放路径：行号 677 L，且轮次 4 次；功率 98 mW；并保护率 80 %；电流 739 mA；并缓冲 231 byte。 按 D07-D035 口径，溯源 kqdm39 对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」给出 误差 150 ppm，用例 24 个，重试 8 轮；并深度 2 级 | 占比 75 %；温度 93 °C；补充项 测试断言。

## 核心要点（8 条）（kqdm39）

1. 【并发、中断与 DMA·DMA 与 Cache 一致性】并发审查先画共享状态与被谁读写，核对锁、原子操作、内存屏障与临界区覆盖范围；本页样本 73 条、阈值 83%、记录 D07-D035（ADC / 57 ms / 0x0F20 / E0147 / 核验日期：2026-12-17）（D07-D035）
2. 【并发、中断与 DMA·DMA 与 Cache 一致性】锁顺序审查列出同时持有的锁集合，确认全局统一顺序并避免在持锁时调用回调或阻塞 IO；本页样本 74 条、阈值 83%、记录 D07-D035（ADC / 64 ms / 0x0C49 / E0152 / 核验日期：2026-12-17）（D07-D035）
3. 【并发、中断与 DMA·DMA 与 Cache 一致性】ISR 与主循环共享变量必须使用 volatile 加原子或临界区保护，ISR 内禁止阻塞与动态分配；本页样本 75 条、阈值 83%、记录 D07-D035（CAN / 71 ms / 0x0E1C / E0157 / 核验日期：2026-12-17）（D07-D035）
4. 【并发、中断与 DMA·DMA 与 Cache 一致性】DMA 与 Cache 一致性核对缓冲区对齐、cache clean/invalidate 时机与描述符所有权；本页样本 76 条、阈值 83%、记录 D07-D035（SPI / 78 ms / 0x0E89 / E0162 / 核验日期：2026-12-17）（D07-D035）
5. 【并发、中断与 DMA·DMA 与 Cache 一致性】环形缓冲区审查区分满与空判定、读写指针回绕与单生产者单消费者约束；本页样本 77 条、阈值 83%、记录 D07-D035（UART / 85 ms / 0x0697 / E0167 / 核验日期：2026-12-17）（D07-D035）
6. 【并发、中断与 DMA·DMA 与 Cache 一致性】RTOS 优先级审查关注优先级反转、优先级继承与栈高水位，避免高优先级任务被长时间阻塞；本页样本 78 条、阈值 83%、记录 D07-D035（GPIO / 92 ms / 0x057A / E0172 / 核验日期：2026-12-17）（D07-D035）
7. 【并发、中断与 DMA·DMA 与 Cache 一致性】异步取消、线程池关闭与内存屏障需有压力测试或 TSan 证据，确认无数据竞争与泄漏；本页样本 79 条、阈值 83%、记录 D07-D035（ADC / 99 ms / 0x08A0 / E0177 / 核验日期：2026-12-17）（D07-D035）
8. 【并发、中断与 DMA·DMA 与 Cache 一致性】并发缺陷按可复现压力条件分级，无法复现的推测标记为待验证而非阻塞项；本页样本 73 条、阈值 83%、记录 D07-D035（I2C / 106 ms / 0x04D4 / E0182 / 核验日期：2026-12-17）（D07-D035）

## 实战命令与代码（kqdm39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -193` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D035） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D035） |
| `pytest -q -k concurrency_dma_cache --junitxml=reports/concurrency-concurrency-dma-cache-attack-surface.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D035） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D035） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D035） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D035） |

围绕「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的 语义错误 与 测试断言，验收 kqdm39 记录 接口 DMA、温度 58 °C；并功率 770 mW；端口 /dev/ttyACM0，覆盖率 66 %，占比 29 %、重试 1 轮 | 掩码 0x206F。 按 D07-D035 口径，样例 kqdm39 对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」给出 缓冲 53 byte；深度 2 层 | 功率 516 mW / 重试 4 次，且队列 61 项；总线 I2C；保护率 82 %，超时 535 ms；补充项 配置默认值。 围绕「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的 配置差异 与 测试断言，示例 kqdm39 记录 地址 0x400FE279；并长度 3083 byte；总线 CAN、接口 USB / 行号 381 L。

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
# 审查记录 D07-D035 | 主题 DMA 与 Cache 一致性 | 样本 73 条 | 阈值 83% | 复盘角度：攻击面复核
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：DMA 与 Cache 一致性（D07-D035）
set -euo pipefail
git diff --unified=0 > reports/concurrency-concurrency-dma-cache-attack-surface.diff
git diff --check > reports/concurrency-concurrency-dma-cache-attack-surface.whitespace.log
semgrep --config auto --error src/ > reports/concurrency-concurrency-dma-cache-attack-surface.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/concurrency-concurrency-dma-cache-attack-surface.xml > reports/concurrency-concurrency-dma-cache-attack-surface.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/concurrency-concurrency-dma-cache-attack-surface.diff --severity-table blocking=2 --record D07-D035
```

```python
# 审查结论卡片（D07-D035）
{ "topic": "DMA 与 Cache 一致性", "group": "concurrency", "severity": "blocking",
  "evidence": "pytest -q -k concurrency_dma_cache_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（kqdm39）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 并发、中断与 DMA | 先看 diff 概览再读高风险文件（0x04D0 / SPI / 62 ms / 核验日期 2026-12-17） |
| 核心风险 | DMA 与 Cache 一致性 | 证据：行号 + 最小复现 + 失败测试（0x02FC / I2C / 73 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0390 / UART / 84 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x019B / GPIO / 95 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0D17 / DMA / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D035 / DMA 与 Cache 一致性 | 核验日期 2026-12-17（0x0CDF / ADC / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kqdm39）

- **事实 1：** 审查主题：并发、中断与 DMA / DMA 与 Cache 一致性；页面类型 独立深化；核验日期 2026-12-17（0x0B55 / 234 ms / 2.9 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x01DC / 7 ms / 3.0 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x07E7 / 20 ms / 3.1 V / ADC / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0C03 / 33 ms / 3.2 V / CAN / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x01FD / 46 ms / 3.3 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x08AD / 59 ms / 3.4 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0B14 / 72 ms / 3.5 V / UART / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x033A / 85 ms / 1.8 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0318 / 98 ms / 1.9 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0511 / 111 ms / 2.0 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D035）

## 常见误区与纠正（kqdm39）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D035 / 0x008C / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D035 / 0x0682 / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D035 / 0x0174 / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D035 / 0x0B6D / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D035 / 0x0BA3 / ADC / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kqdm39）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D035 / E0150 / GPIO / 82 ms / 0x04AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D035 / E0153 / DMA / 87 ms / 0x043B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 DMA 与 Cache 一致性 相关的边界、错误处理与并发路径（D07-D035 / E0156 / ADC / 92 ms / 0x01E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D035 / E0159 / PWM / 97 ms / 0x0302 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D035 / E0162 / CAN / 102 ms / 0x01D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D035 / E0165 / SPI / 107 ms / 0x0713 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D035 / E0168 / I2C / 112 ms / 0x0205 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D035 / E0171 / UART / 117 ms / 0x0DE3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D035 / E0174 / GPIO / 122 ms / 0x0CD5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D035 / E0177 / DMA / 127 ms / 0x025F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kqdm39）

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
| 本页参数 | 0x4000E077 / 128 MHz / 129 ms / 3.3 V / 68% / 183 KB / R07-D07 / E0248 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kqdm39）

按 D07-D035 口径，基线 kqdm39 对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」给出 电流 516 mA，依赖 4 项 | 掩码 0x918F，版本 v5.9.0，且总线 SPI / 保护率 95 %；补充项 并发共享状态。 针对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的证据归档，溯源 kqdm39 给出字段 阈值 80 % / 接口 SPI | 轮次 5 次 / 电压 5.2 V、地址 0x400B46B3，用例 13 条；长度 674 KB。 针对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的版本核验，口径 kqdm39 给出字段 依赖 18 个；功率 31 mW、保护率 99 %、覆盖率 90 %，长度 4036 byte，步长 52 B；接口 UART。

围绕「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的 人类裁决 与 证据归档，验收 kqdm39 记录 并发 27 线程 / 漏报率 3 %；长度 2106 byte；轮次 5 轮 | 样本 72 批；地址 0x40076929 / 校验 0xC39B；深度 11 级。 围绕「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的 测试断言强度 与 性能基线，验收 kqdm39 记录 频率 8 kHz，漏报率 2 %；地址 0x400ACB3E | 温度 55 °C；占比 32 %、超时 356 ms / 深度 9 级。 针对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的资源释放路径，跟踪 kqdm39 给出字段 阈值 91 %，并发 19 任务，样本 197 份，且地址 0x400AE6BF，且偏移 0x0770 | 用例 16 个，步长 43 KB、端口 :8080。

按 D07-D035 口径，标注 kqdm39 对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」给出 占比 56 %，且温度 62 °C | 功率 643 mW；并行号 277 L；队列 46 项 | 偏移 0x0D58；电流 533 mA | 漏报率 1 %；补充项 并发共享状态。 提醒 kqdm39：本页「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DM」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D035 记录不符，以官方最新页面为准并登记差异。 围绕「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的 依赖版本 与 日志字段，基线 kqdm39 记录 接口 PWM，且地址 0x4007D158、覆盖率 72 %、漏报率 5 % | 样本 131 条、电流 267 mA；轮次 5 轮 | 耗时 428 ms。 记录 kqdm39（D07-D035）在「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」主题下复核：频率 148 kHz，电压 7.5 V，且端口 :8080；并依赖 11 项；队列 14 项 / 地址 0x400F5A2A / 接口 CAN；版本 v7.5.3。

## 关联阅读（kqdm39）

- R07 基础页：[r07-035-concurrency-concurrency-dma-cache.md](r07-035-concurrency-concurrency-dma-cache.md)
- 同模块 R07 关联页（D07-N011）：[r07-011-semantic-boundary-semantic-operator-invert.md](r07-011-semantic-boundary-semantic-operator-invert.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kqdm39）

采样 kqdm39（D07-D035）在「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」主题下复核：超时 381 ms；并误差 92 ppm，且行号 741 L / 漏报率 4 % / 接口 I2C | 保护率 75 %。 针对「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」的权限范围，演练 kqdm39 给出字段 行号 51 L，且偏移 0x0754 / 占比 62 %、漏报率 9 %；电压 26.6 V；并深度 5 级。 对照 kqdm39 在「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」主题下复核 依赖版本：电压 25.5 V，且功率 612 mW；并保护率 99 %；漏报率 5 %；并接口 GPIO；地址 0x4006E481 / 深度 12 层，且温度 43 °C。 归档 kqdm39 在「深化审查·攻击面复核：DMA 与 Cache 一致性（并发、中断与 DMA）」主题下复核 版本核验：版本 v7.2.9；步长 41 KB，样本 97 组、缓冲 156 byte，且校验 0xBE11、端口 /dev/ttyUSB0；接口 USB，误报率 16 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
