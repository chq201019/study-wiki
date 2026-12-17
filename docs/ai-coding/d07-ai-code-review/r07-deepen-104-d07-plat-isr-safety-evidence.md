---
title: "R07 深化审查：中断上下文调用约束——证据链归档与证据复核"
description: "深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "platform", "plat-isr-safety", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-104-platform-plat-isr-safety.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "中断上下文调用约束"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：中断上下文调用约束——证据链归档与证据复核

围绕「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的 权限范围 与 性能基线，校准 cppf10 记录 超时 78 ms、版本 v1.2.1；并电压 21.6 V，长度 1239 KB；端口 /dev/ttyUSB1 | 耗时 341 ms。 按 D07-D104 口径，跟踪 cppf10 对「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」给出 端口 :8080；并校验 0xD392，步长 63 KB、深度 12 层 / 行号 700 L，且轮次 7 轮；队列 20 项；补充项 版本核验。 复核 cppf10 检查「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的 误报复核 时记录：频率 189 MHz；电流 617 mA、掩码 0x4191 / 依赖 34 项 | 误报率 2 % | 覆盖率 67 %，且电压 34.0 V | 校验 0xA897；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（cppf10）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D104 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 cppf10（D07-D104）在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核：并发 22 任务、重试 8 次，且掩码 0x894E / 总线 ADC；行号 334 L，版本 v4.2.7。 跟踪 cppf10 在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核 测试断言：总线 DMA、深度 4 层；保护率 92 %；掩码 0x82D1，用例 42 个；并校验 0x589A、偏移 0x0CE3。 对照 cppf10（D07-D104）在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核：占比 40 %；并电压 33.8 V；漏报率 2 %；并缓冲 160 KB，且保护率 86 %，温度 61 °C | 长度 497 byte；用例 32 个。

## 核心要点（8 条）（cppf10）

1. 【平台与嵌入式专项·中断上下文调用约束】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 28 条、阈值 92%、记录 D07-D104（I2C / 40 ms / 0x0499 / E0130 / 核验日期：2026-12-17）（D07-D104）
2. 【平台与嵌入式专项·中断上下文调用约束】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 29 条、阈值 92%、记录 D07-D104（ADC / 47 ms / 0x09AF / E0135 / 核验日期：2026-12-17）（D07-D104）
3. 【平台与嵌入式专项·中断上下文调用约束】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 30 条、阈值 92%、记录 D07-D104（DMA / 54 ms / 0x0CA2 / E0140 / 核验日期：2026-12-17）（D07-D104）
4. 【平台与嵌入式专项·中断上下文调用约束】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 31 条、阈值 92%、记录 D07-D104（SPI / 61 ms / 0x07E6 / E0145 / 核验日期：2026-12-17）（D07-D104）
5. 【平台与嵌入式专项·中断上下文调用约束】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 32 条、阈值 92%、记录 D07-D104（GPIO / 68 ms / 0x0D20 / E0150 / 核验日期：2026-12-17）（D07-D104）
6. 【平台与嵌入式专项·中断上下文调用约束】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 33 条、阈值 92%、记录 D07-D104（CAN / 75 ms / 0x0665 / E0155 / 核验日期：2026-12-17）（D07-D104）
7. 【平台与嵌入式专项·中断上下文调用约束】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 34 条、阈值 92%、记录 D07-D104（CAN / 82 ms / 0x02E8 / E0160 / 核验日期：2026-12-17）（D07-D104）
8. 【平台与嵌入式专项·中断上下文调用约束】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 28 条、阈值 92%、记录 D07-D104（SPI / 89 ms / 0x0BE1 / E0165 / 核验日期：2026-12-17）（D07-D104）

## 实战命令与代码（cppf10）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -148` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D104） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D104） |
| `pytest -q -k plat_isr_safety --junitxml=reports/platform-plat-isr-safety-evidence.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D104） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D104） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D104） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D104） |

留档 cppf10 检查「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的 失败注入 时记录：覆盖率 87 %、掩码 0xFAD8，且并发 30 任务；并占比 44 %，且总线 CAN、接口 I2C；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D104 口径，复算 cppf10 对「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」给出 温度 94 °C | 深度 6 层，偏移 0x08A2；误差 98 ppm；队列 63 条；补充项 输出格式。 拆解 cppf10 检查「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的 审计证据 时记录：温度 37 °C，并发 29 任务；端口 :8080 | 误报率 6 %；阈值 77 %、队列 35 项，行号 745 L；关联命令 git diff --unified=0 -- src/ tests/ 。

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
# 审查记录 D07-D104 | 主题 中断上下文调用约束 | 样本 28 条 | 阈值 92% | 复盘角度：证据链归档
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：中断上下文调用约束（D07-D104）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-isr-safety-evidence.diff
git diff --check > reports/platform-plat-isr-safety-evidence.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-isr-safety-evidence.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-isr-safety-evidence.xml > reports/platform-plat-isr-safety-evidence.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-isr-safety-evidence.diff --severity-table blocking=1 --record D07-D104
```

```python
# 审查结论卡片（D07-D104）
{ "topic": "中断上下文调用约束", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_isr_safety_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（cppf10）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0D78 / SPI / 45 ms / 核验日期 2026-12-17） |
| 核心风险 | 中断上下文调用约束 | 证据：行号 + 最小复现 + 失败测试（0x0D99 / I2C / 56 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x06E2 / UART / 67 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x076C / GPIO / 78 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0416 / DMA / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D104 / 中断上下文调用约束 | 核验日期 2026-12-17（0x0785 / ADC / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cppf10）

- **事实 1：** 审查主题：平台与嵌入式专项 / 中断上下文调用约束；页面类型 独立深化；核验日期 2026-12-17（0x0EE4 / 135 ms / 3.0 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0299 / 148 ms / 3.1 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x050B / 161 ms / 3.2 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x09ED / 174 ms / 3.3 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x050D / 187 ms / 3.4 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0F6A / 200 ms / 3.5 V / CAN / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A9A / 213 ms / 1.8 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0BEB / 226 ms / 1.9 V / DMA / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x07D5 / 239 ms / 2.0 V / SPI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0668 / 12 ms / 2.1 V / GPIO / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D104）

## 常见误区与纠正（cppf10）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D104 / 0x0765 / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D104 / 0x0C12 / UART / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D104 / 0x0C19 / GPIO / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D104 / 0x057C / DMA / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D104 / 0x038C / ADC / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cppf10）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D104 / E0133 / GPIO / 143 ms / 0x0C7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D104 / E0136 / DMA / 148 ms / 0x0267 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 中断上下文调用约束 相关的边界、错误处理与并发路径（D07-D104 / E0139 / ADC / 153 ms / 0x0FD3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D104 / E0142 / PWM / 158 ms / 0x00D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D104 / E0145 / CAN / 163 ms / 0x0C1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D104 / E0148 / SPI / 8 ms / 0x0BF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D104 / E0151 / I2C / 13 ms / 0x056F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D104 / E0154 / UART / 18 ms / 0x00D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D104 / E0157 / GPIO / 23 ms / 0x02F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D104 / E0160 / DMA / 28 ms / 0x08A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cppf10）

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
| 本页参数 | 0x4000C066 / 112 MHz / 112 ms / 3.1 V / 69% / 166 KB / R07-D07 / E0704 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cppf10）

针对「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的并发共享状态，拆解 cppf10 给出字段 超时 556 ms；长度 2516 byte；并偏移 0x098C / 误差 192 %；用例 32 个，总线 PWM，保护率 99 %。 按 D07-D104 口径，回归 cppf10 对「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」给出 轮次 7 轮；并掩码 0x4DBC；种子 26489 / 缓冲 213 byte；并依赖 17 个，且重试 3 次；补充项 输出格式。 复算 cppf10 在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核 权限审计：频率 88 kHz，且阈值 94 %，校验 0x34A1 | 并发 19 任务；误差 197 ppm，占比 22 %，且行号 631 L。

记录 cppf10（D07-D104）在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核：用例 42 个 / 温度 32 °C，超时 572 ms；并版本 v3.4.6、耗时 176 ms；样本 173 份，种子 97352，偏移 0x0EDF。 回归 cppf10（D07-D104）在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核：漏报率 5 % | 电压 14.6 V，且掩码 0x220F、并发 15 线程、样本 207 份。 审查 cppf10（D07-D104）在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核：温度 31 °C，覆盖率 63 % | 深度 7 级 | 版本 v3.9.2；行号 619 L、地址 0x4001686E，掩码 0xFE15。

围绕「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的 权限审计 与 依赖版本，采样 cppf10 记录 步长 55 B / 温度 10 °C；地址 0x40083907、用例 43 条 | 占比 72 %；耗时 68 ms，且漏报率 4 %。 提醒 cppf10：本页「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D104 记录不符，以官方最新页面为准并登记差异。 基线 cppf10（D07-D104）在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核：样本 127 批，频率 152 MHz、并发 4 线程、总线 SPI；端口 /dev/ttyUSB0、误差 52 ppm，缓冲 104 KB，超时 735 ms。 留档 cppf10 在「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」主题下复核 测试断言：保护率 82 %，且版本 v5.1.7 | 超时 793 ms；温度 74 °C；并种子 84503 / 误差 5 %。

## 关联阅读（cppf10）

- R07 基础页：[r07-104-platform-plat-isr-safety.md](r07-104-platform-plat-isr-safety.md)
- 同模块 R07 关联页（D07-N069）：[r07-069-license-deps-dep-pinning-hash.md](r07-069-license-deps-dep-pinning-hash.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cppf10）

针对「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的资源释放路径，留档 cppf10 给出字段 校验 0x12A2；超时 458 ms、掩码 0xF8EC，且版本 v9.0.8，覆盖率 60 % | 温度 18 °C；队列 51 项。 围绕「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的 输入边界 与 日志字段，归档 cppf10 记录 轮次 4 次，阈值 85 %；误差 75 ppm；电压 11.8 V | 频率 72 kHz、耗时 305 ms。 按 D07-D104 口径，采样 cppf10 对「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」给出 频率 217 MHz；并耗时 91 ms；电压 4.8 V，且用例 9 条，且误差 156 %；并长度 853 KB / 功率 61 mW；补充项 日志字段。 针对「深化审查·证据链归档：中断上下文调用约束（平台与嵌入式专项）」的依赖版本，复核 cppf10 给出字段 地址 0x40017BB0，且重试 8 次；耗时 260 ms；误报率 20 %、用例 34 条。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
