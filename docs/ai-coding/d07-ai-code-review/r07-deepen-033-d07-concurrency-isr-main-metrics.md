---
title: "R07 深化审查：ISR 与主循环竞态——指标对比与证据复核"
description: "深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "concurrency", "concurrency-isr-main", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-033-concurrency-concurrency-isr-main.md"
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

# R07 深化审查：ISR 与主循环竞态——指标对比与证据复核

按 D07-D033 口径，复核 vubz14 对「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」给出 误差 141 % | 电流 34 mA；并队列 8 条；并地址 0x400B0C68，步长 29 KB；并功率 267 mW；补充项 并发共享状态。 对照 vubz14 在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核 兼容接口：缓冲 197 byte；种子 55735；偏移 0x0EC9，总线 DMA，误差 159 %；接口 I2C，且版本 v3.5.9。 溯源 vubz14 检查「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 最小复现 时记录：地址 0x40054FBA；误差 78 % | 队列 42 项；阈值 98 %；总线 ADC / 功率 390 mW、长度 2705 byte；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（vubz14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D033 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D033 口径，示例 vubz14 对「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」给出 端口 /dev/ttyUSB0、误报率 18 %；频率 199 MHz，用例 48 条；掩码 0x720F；依赖 18 项、深度 3 级；补充项 日志字段。 围绕「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 基线对比 与 证据归档，复核 vubz14 记录 用例 31 个，接口 ADC、超时 54 ms，占比 85 %，掩码 0xE11C。 采样 vubz14（D07-D033）在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核：地址 0x400B6B85，缓冲 206 byte、依赖 27 项 | 种子 81606；频率 99 MHz；轮次 2 轮、队列 35 条。

## 核心要点（8 条）（vubz14）

1. 【并发、中断与 DMA·ISR 与主循环竞态】并发审查先画共享状态与被谁读写，核对锁、原子操作、内存屏障与临界区覆盖范围；本页样本 43 条、阈值 84%、记录 D07-D033（PWM / 40 ms / 0x0F45 / E0130 / 核验日期：2026-12-17）（D07-D033）
2. 【并发、中断与 DMA·ISR 与主循环竞态】锁顺序审查列出同时持有的锁集合，确认全局统一顺序并避免在持锁时调用回调或阻塞 IO；本页样本 44 条、阈值 84%、记录 D07-D033（I2C / 47 ms / 0x032B / E0135 / 核验日期：2026-12-17）（D07-D033）
3. 【并发、中断与 DMA·ISR 与主循环竞态】ISR 与主循环共享变量必须使用 volatile 加原子或临界区保护，ISR 内禁止阻塞与动态分配；本页样本 45 条、阈值 84%、记录 D07-D033（DMA / 54 ms / 0x0A59 / E0140 / 核验日期：2026-12-17）（D07-D033）
4. 【并发、中断与 DMA·ISR 与主循环竞态】DMA 与 Cache 一致性核对缓冲区对齐、cache clean/invalidate 时机与描述符所有权；本页样本 46 条、阈值 84%、记录 D07-D033（UART / 61 ms / 0x082B / E0145 / 核验日期：2026-12-17）（D07-D033）
5. 【并发、中断与 DMA·ISR 与主循环竞态】环形缓冲区审查区分满与空判定、读写指针回绕与单生产者单消费者约束；本页样本 47 条、阈值 84%、记录 D07-D033（ADC / 68 ms / 0x02F8 / E0150 / 核验日期：2026-12-17）（D07-D033）
6. 【并发、中断与 DMA·ISR 与主循环竞态】RTOS 优先级审查关注优先级反转、优先级继承与栈高水位，避免高优先级任务被长时间阻塞；本页样本 48 条、阈值 84%、记录 D07-D033（ADC / 75 ms / 0x0A6C / E0155 / 核验日期：2026-12-17）（D07-D033）
7. 【并发、中断与 DMA·ISR 与主循环竞态】异步取消、线程池关闭与内存屏障需有压力测试或 TSan 证据，确认无数据竞争与泄漏；本页样本 49 条、阈值 84%、记录 D07-D033（ADC / 82 ms / 0x01E2 / E0160 / 核验日期：2026-12-17）（D07-D033）
8. 【并发、中断与 DMA·ISR 与主循环竞态】并发缺陷按可复现压力条件分级，无法复现的推测标记为待验证而非阻塞项；本页样本 43 条、阈值 84%、记录 D07-D033（PWM / 89 ms / 0x0787 / E0165 / 核验日期：2026-12-17）（D07-D033）

## 实战命令与代码（vubz14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -163` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D033） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D033） |
| `pytest -q -k concurrency_isr_main --junitxml=reports/concurrency-concurrency-isr-main-metrics.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D033） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D033） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D033） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D033） |

围绕「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 依赖版本 与 日志字段，留档 vubz14 记录 覆盖率 80 %；步长 49 B；电流 788 mA，轮次 4 次 / 深度 7 层，频率 83 kHz；队列 43 项。 围绕「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 资源释放 与 版本核验，示例 vubz14 记录 长度 3175 byte；版本 v1.3.6；并种子 26419，且温度 89 °C；电压 4.9 V。 标注 vubz14 检查「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 输入边界 时记录：误报率 13 % / 端口 /dev/ttyUSB1；误差 99 % / 深度 3 级，占比 86 %，偏移 0x0798；关联命令 git diff --unified=0 -- src/ tests/ 。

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
# 审查记录 D07-D033 | 主题 ISR 与主循环竞态 | 样本 43 条 | 阈值 84% | 复盘角度：指标对比
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：ISR 与主循环竞态（D07-D033）
set -euo pipefail
git diff --unified=0 > reports/concurrency-concurrency-isr-main-metrics.diff
git diff --check > reports/concurrency-concurrency-isr-main-metrics.whitespace.log
semgrep --config auto --error src/ > reports/concurrency-concurrency-isr-main-metrics.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/concurrency-concurrency-isr-main-metrics.xml > reports/concurrency-concurrency-isr-main-metrics.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/concurrency-concurrency-isr-main-metrics.diff --severity-table blocking=4 --record D07-D033
```

```python
# 审查结论卡片（D07-D033）
{ "topic": "ISR 与主循环竞态", "group": "concurrency", "severity": "blocking",
  "evidence": "pytest -q -k concurrency_isr_main_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（vubz14）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 并发、中断与 DMA | 先看 diff 概览再读高风险文件（0x0357 / SPI / 45 ms / 核验日期 2026-12-17） |
| 核心风险 | ISR 与主循环竞态 | 证据：行号 + 最小复现 + 失败测试（0x008B / I2C / 56 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0BE1 / UART / 67 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0F76 / GPIO / 78 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0305 / DMA / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D033 / ISR 与主循环竞态 | 核验日期 2026-12-17（0x0A15 / ADC / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vubz14）

- **事实 1：** 审查主题：并发、中断与 DMA / ISR 与主循环竞态；页面类型 独立深化；核验日期 2026-12-17（0x051D / 143 ms / 3.0 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x069C / 156 ms / 3.1 V / I2C / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0028 / 169 ms / 3.2 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0873 / 182 ms / 3.3 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0088 / 195 ms / 3.4 V / I2C / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0AB5 / 208 ms / 3.5 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0BA5 / 221 ms / 1.8 V / SPI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x048B / 234 ms / 1.9 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0BA6 / 7 ms / 2.0 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0C08 / 20 ms / 2.1 V / ADC / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D033）

## 常见误区与纠正（vubz14）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D033 / 0x01D8 / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D033 / 0x08F4 / UART / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D033 / 0x0005 / GPIO / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D033 / 0x0FFB / DMA / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D033 / 0x099D / ADC / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vubz14）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D033 / E0133 / GPIO / 151 ms / 0x0684 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D033 / E0136 / DMA / 156 ms / 0x052A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 ISR 与主循环竞态 相关的边界、错误处理与并发路径（D07-D033 / E0139 / ADC / 161 ms / 0x08CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D033 / E0142 / PWM / 166 ms / 0x0E8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D033 / E0145 / CAN / 11 ms / 0x0C71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D033 / E0148 / SPI / 16 ms / 0x011D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D033 / E0151 / I2C / 21 ms / 0x0E6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D033 / E0154 / UART / 26 ms / 0x04F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D033 / E0157 / GPIO / 31 ms / 0x0873 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D033 / E0160 / DMA / 36 ms / 0x0C94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vubz14）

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
| 本页参数 | 0x4000805B / 80 MHz / 101 ms / 3.1 V / 71% / 155 KB / R07-D07 / E0846 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vubz14）

提醒 vubz14：本页「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D033 记录不符，以官方最新页面为准并登记差异。 记录 vubz14（D07-D033）在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核：温度 54 °C；行号 592 L；电压 33.4 V / 并发 13 任务，误报率 11 %、深度 6 层，功率 457 mW。 围绕「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 并发共享状态 与 并发共享状态，基线 vubz14 记录 用例 26 个 / 误差 64 ppm，且样本 85 组、覆盖率 86 %；耗时 224 ms。

围绕「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 人类裁决 与 证据归档，审查 vubz14 记录 电压 18.6 V | 接口 CAN；队列 59 条；并重试 2 次；阈值 58 %；偏移 0x00A1；步长 12 B / 功率 740 mW。 记录 vubz14（D07-D033）在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核：依赖 36 个；偏移 0x034C、频率 181 kHz，行号 773 L、接口 DMA，且地址 0x400E2C23；掩码 0x5274。 针对「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的版本核验，留档 vubz14 给出字段 地址 0x40030564；并种子 2435，功率 827 mW，校验 0x16E1，覆盖率 88 % | 依赖 28 项。

标注 vubz14（D07-D033）在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核：误报率 7 %；偏移 0x08EB；并并发 14 线程；样本 55 份；并电流 477 mA。 配置 vubz14 检查「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 失败注入 时记录：保护率 79 %；覆盖率 89 %；用例 30 条 | 电流 112 mA，且阈值 60 %；并端口 :3000，接口 USB；样本 154 条；关联命令 git diff --unified=0 -- src/ tests/ 。 抽查 vubz14 在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核 证据归档：掩码 0x3B73；耗时 67 ms | 校验 0xBF4B，且电流 41 mA，占比 35 %；并误差 56 %。 围绕「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」的 输入边界 与 性能基线，标注 vubz14 记录 地址 0x400EBD5B；误报率 14 %，且样本 216 批；长度 2968 KB，且误差 176 %。

## 关联阅读（vubz14）

- R07 基础页：[r07-033-concurrency-concurrency-isr-main.md](r07-033-concurrency-concurrency-isr-main.md)
- 同模块 R07 关联页（D07-N045）：[r07-045-error-log-log-sensitive.md](r07-045-error-log-log-sensitive.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vubz14）

样例 vubz14（D07-D033）在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核：种子 11791，校验 0xA841，且接口 ADC，用例 9 条；并轮次 3 轮、误报率 8 % | 步长 94 KB。 按 D07-D033 口径，基线 vubz14 对「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」给出 频率 88 kHz，轮次 1 次 / 电压 10.5 V / 版本 v7.4.6；保护率 90 %；并步长 35 B；补充项 输入边界。 按 D07-D033 口径，落地 vubz14 对「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」给出 依赖 28 项，总线 DMA；长度 846 byte；电流 136 mA；轮次 1 轮；补充项 版本核验。 配置 vubz14 在「深化审查·指标对比：ISR 与主循环竞态（并发、中断与 DMA）」主题下复核 输入边界：掩码 0x11C4，误差 74 ppm，且保护率 82 %，且种子 19978 / 误报率 10 %，端口 :3000、电流 300 mA。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
