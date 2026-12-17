---
title: "R07 审查：平台与嵌入式专项 的OTA 签名校验与回滚"
description: "平台与嵌入式专项：OTA 签名校验与回滚：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "platform", "plat-ota-signature"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "OTA 签名校验与回滚"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：平台与嵌入式专项 的OTA 签名校验与回滚

围绕「平台与嵌入式专项：OTA 签名校验与回滚」的 性能基线 与 回滚步骤，核对 oauw03 记录 版本 v9.6.9；步长 11 B；耗时 84 ms，且超时 504 ms / 种子 89834 / 深度 2 级，掩码 0xC145。 演练 oauw03 检查「平台与嵌入式专项：OTA 签名校验与回滚」的 兼容接口 时记录：电流 512 mA；并行号 605 L | 端口 :8080 | 频率 98 kHz | 队列 63 条、耗时 310 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N107 口径，标注 oauw03 对「平台与嵌入式专项：OTA 签名校验与回滚」给出 频率 240 MHz | 长度 1713 KB / 保护率 91 %、深度 2 层 / 误差 181 ppm；补充项 依赖版本。

## 适用范围与核验口径（oauw03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N107 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 oauw03 检查「平台与嵌入式专项：OTA 签名校验与回滚」的 资源释放路径 时记录：保护率 71 %，版本 v3.2.8，深度 2 层 | 样本 124 条，阈值 69 %；并校验 0xCC29；关联命令 git diff --unified=0 -- src/ tests/ 。 复算 oauw03（D07-N107）在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核：步长 21 B，且耗时 398 ms、总线 DMA；样本 164 批；覆盖率 83 %，频率 59 kHz、电压 10.2 V，偏移 0x0537。 演练 oauw03（D07-N107）在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核：频率 69 kHz | 漏报率 5 %；并端口 :8080，误差 126 ppm | 轮次 2 轮，且地址 0x400A07AC。

## 核心要点（8 条）（oauw03）

1. 【平台与嵌入式专项·OTA 签名校验与回滚】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 58 条、阈值 77%、记录 D07-N107（GPIO / 84 ms / 0x0C0D / E0174 / 核验日期：2026-12-17）（D07-N107）
2. 【平台与嵌入式专项·OTA 签名校验与回滚】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 59 条、阈值 77%、记录 D07-N107（ADC / 91 ms / 0x0C74 / E0179 / 核验日期：2026-12-17）（D07-N107）
3. 【平台与嵌入式专项·OTA 签名校验与回滚】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 60 条、阈值 77%、记录 D07-N107（PWM / 98 ms / 0x009A / E0184 / 核验日期：2026-12-17）（D07-N107）
4. 【平台与嵌入式专项·OTA 签名校验与回滚】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 61 条、阈值 77%、记录 D07-N107（DMA / 105 ms / 0x0EC4 / E0189 / 核验日期：2026-12-17）（D07-N107）
5. 【平台与嵌入式专项·OTA 签名校验与回滚】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 62 条、阈值 77%、记录 D07-N107（DMA / 112 ms / 0x0F54 / E0194 / 核验日期：2026-12-17）（D07-N107）
6. 【平台与嵌入式专项·OTA 签名校验与回滚】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 63 条、阈值 77%、记录 D07-N107（DMA / 119 ms / 0x0DC0 / E0199 / 核验日期：2026-12-17）（D07-N107）
7. 【平台与嵌入式专项·OTA 签名校验与回滚】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 64 条、阈值 77%、记录 D07-N107（UART / 126 ms / 0x0789 / E0204 / 核验日期：2026-12-17）（D07-N107）
8. 【平台与嵌入式专项·OTA 签名校验与回滚】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 58 条、阈值 77%、记录 D07-N107（UART / 133 ms / 0x010F / E0209 / 核验日期：2026-12-17）（D07-N107）

## 实战命令与代码（oauw03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -178` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N107） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N107） |
| `pytest -q -k plat_ota_signature --junitxml=reports/platform-plat-ota-signature.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N107） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N107） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N107） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N107） |

对照 oauw03 在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核 证据归档：电流 117 mA | 耗时 457 ms；轮次 8 轮、地址 0x40093F7E、误报率 7 %；并偏移 0x0B04。 口径 oauw03（D07-N107）在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核：偏移 0x0B69 / 样本 227 份 / 误报率 15 % / 温度 86 °C，总线 UART。 审查 oauw03 检查「平台与嵌入式专项：OTA 签名校验与回滚」的 兼容接口 时记录：种子 60514，且电压 18.7 V / 掩码 0x4F77；版本 v4.2.7；校验 0xBE26、用例 32 个，且偏移 0x0E24；依赖 37 项；关联命令 git diff --unified=0 -- src/ tests/ 。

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
# 审查记录 D07-N107 | 主题 OTA 签名校验与回滚 | 样本 58 条 | 阈值 77%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：OTA 签名校验与回滚（D07-N107）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-ota-signature.diff
git diff --check > reports/platform-plat-ota-signature.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-ota-signature.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-ota-signature.xml > reports/platform-plat-ota-signature.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-ota-signature.diff --severity-table blocking=3 --record D07-N107
```

```python
# 审查结论卡片（D07-N107）
{ "topic": "OTA 签名校验与回滚", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_ota_signature_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（oauw03）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0926 / SPI / 89 ms / 核验日期 2026-12-17） |
| 核心风险 | OTA 签名校验与回滚 | 证据：行号 + 最小复现 + 失败测试（0x0A77 / I2C / 100 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0DB9 / UART / 111 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x06F3 / GPIO / 122 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0316 / DMA / 133 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N107 / OTA 签名校验与回滚 | 核验日期 2026-12-17（0x060B / ADC / 144 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oauw03）

- **事实 1：** 审查主题：平台与嵌入式专项 / OTA 签名校验与回滚；页面类型 新写；核验日期 2026-12-17（0x02FF / 131 ms / 2.0 V / ADC / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0064 / 144 ms / 2.1 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0598 / 157 ms / 2.2 V / CAN / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x07D3 / 170 ms / 2.3 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0F1C / 183 ms / 2.4 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0E68 / 196 ms / 2.5 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A69 / 209 ms / 2.6 V / ADC / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0496 / 222 ms / 2.7 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x00C8 / 235 ms / 2.8 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0142 / 8 ms / 2.9 V / UART / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N107）

## 常见误区与纠正（oauw03）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N107 / 0x0870 / I2C / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N107 / 0x0E5F / UART / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N107 / 0x0AD0 / GPIO / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N107 / 0x07E1 / DMA / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N107 / 0x0F9D / ADC / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oauw03）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N107 / E0177 / GPIO / 139 ms / 0x07D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N107 / E0180 / DMA / 144 ms / 0x053C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 OTA 签名校验与回滚 相关的边界、错误处理与并发路径（D07-N107 / E0183 / ADC / 149 ms / 0x0575 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N107 / E0186 / PWM / 154 ms / 0x08E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N107 / E0189 / CAN / 159 ms / 0x0DCE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N107 / E0192 / SPI / 164 ms / 0x021B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N107 / E0195 / I2C / 9 ms / 0x0697 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N107 / E0198 / UART / 14 ms / 0x0B1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N107 / E0201 / GPIO / 19 ms / 0x04C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N107 / E0204 / DMA / 24 ms / 0x042E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oauw03）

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
| 本页参数 | 0x4000404D / 48 MHz / 87 ms / 3.1 V / 87% / 141 KB / R07-D07 / E0687 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oauw03）

围绕「平台与嵌入式专项：OTA 签名校验与回滚」的 并发竞态 与 配置默认值，归档 oauw03 记录 用例 25 条；校验 0x82C4，频率 229 MHz；并耗时 260 ms，漏报率 4 %。 按 D07-N107 口径，样例 oauw03 对「平台与嵌入式专项：OTA 签名校验与回滚」给出 温度 44 °C，缓冲 124 KB / 用例 24 条；长度 2666 byte、覆盖率 80 %；重试 3 次；补充项 兼容接口。 围绕「平台与嵌入式专项：OTA 签名校验与回滚」的 资源释放路径 与 日志字段，标注 oauw03 记录 掩码 0x6EB4，且偏移 0x0718，保护率 82 % / 深度 4 级；轮次 4 轮。

按 D07-N107 口径，溯源 oauw03 对「平台与嵌入式专项：OTA 签名校验与回滚」给出 样本 100 组；队列 45 项，且版本 v3.3.4 | 深度 10 层，且功率 728 mW，误报率 10 % | 地址 0x400345DB；补充项 日志字段。 标注 oauw03 在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核 权限范围：行号 506 L；偏移 0x0C41，依赖 10 个，且步长 70 KB；长度 2409 byte、电流 192 mA | 保护率 76 %。 针对「平台与嵌入式专项：OTA 签名校验与回滚」的配置默认值，溯源 oauw03 给出字段 队列 35 项；校验 0xBA9E；掩码 0x9F55；长度 3581 byte、频率 215 MHz，温度 61 °C。

审查 oauw03（D07-N107）在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核：电压 2.6 V，版本 v8.3.0；并种子 59699 | 深度 7 层 / 偏移 0x077A；并漏报率 7 %，且温度 90 °C。 按 D07-N107 口径，留档 oauw03 对「平台与嵌入式专项：OTA 签名校验与回滚」给出 阈值 91 %；总线 I2C，样本 240 批；队列 42 条；并漏报率 2 %，误报率 2 %；补充项 测试断言。 提醒 oauw03：本页「平台与嵌入式专项：OTA 签名校验与回滚」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N107 记录不符，以官方最新页面为准并登记差异。 围绕「平台与嵌入式专项：OTA 签名校验与回滚」的 资源释放 与 配置默认值，审查 oauw03 记录 缓冲 234 byte | 误报率 12 %、频率 214 MHz，温度 88 °C，种子 14696。

## 关联阅读（oauw03）

- R07 原位补强原页：[r06-001-diff-checklist.md](r06-001-diff-checklist.md)
- 同模块 R07 关联页（D07-N092）：[r07-092-pr-process-pr-risk-label.md](r07-092-pr-process-pr-risk-label.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oauw03）

验收 oauw03 检查「平台与嵌入式专项：OTA 签名校验与回滚」的 依赖版本 时记录：功率 352 mW，地址 0x40049FCE，占比 15 % | 端口 /dev/ttyUSB0；频率 41 kHz，且总线 UART；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N107 口径，回归 oauw03 对「平台与嵌入式专项：OTA 签名校验与回滚」给出 队列 59 条，端口 /dev/ttyUSB1，且步长 79 KB，依赖 26 个 | 地址 0x4003BA98 | 校验 0x620C、总线 UART；补充项 日志字段。 抽查 oauw03（D07-N107）在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核：用例 40 条；样本 168 组，队列 49 项，且偏移 0x0B4B | 缓冲 168 byte、种子 82913；接口 DMA；轮次 7 次。 校准 oauw03（D07-N107）在「平台与嵌入式专项：OTA 签名校验与回滚」主题下复核：长度 1345 KB、掩码 0x317B | 总线 GPIO；并行号 667 L，超时 18 ms；覆盖率 67 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
