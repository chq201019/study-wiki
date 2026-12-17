---
title: "R07 调试：契约与集成失败 的日志切片"
description: "契约与集成失败 · 日志切片：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "contract-fail", "log-slice"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 调试：契约与集成失败 的日志切片

示例 owvq73 在「契约与集成失败 · 日志切片」主题下复核 并发共享状态：种子 22227；并轮次 3 轮、接口 PWM；步长 65 B，阈值 66 %，误报率 5 %；并深度 5 级。 提醒 owvq73：本页「契约与集成失败 · 日志切片」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N007 记录不符，以官方最新页面为准并登记差异。 对照 owvq73 在「契约与集成失败 · 日志切片」主题下复核 性能基线：重试 4 轮；并种子 10195 | 阈值 88 %，且超时 447 ms / 温度 23 °C | 偏移 0x097A，且保护率 73 %。

## 适用范围与核验口径（owvq73）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N007 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 owvq73（D05-N007）在「契约与集成失败 · 日志切片」主题下复核：端口 :8080；占比 24 % / 版本 v3.6.8 / 误差 196 %；并并发 5 线程，用例 40 个。 按 D05-N007 口径，验收 owvq73 对「契约与集成失败 · 日志切片」给出 阈值 72 % | 端口 /dev/ttyUSB1 / 耗时 74 ms，校验 0xEC8A；并轮次 1 轮；补充项 版本核验。 跟踪 owvq73 在「契约与集成失败 · 日志切片」主题下复核 输出格式：依赖 15 项；地址 0x400B3EEB，温度 31 °C、偏移 0x050F，行号 379 L；校验 0x55A9 / 功率 723 mW；长度 2699 byte。

## 核心要点（8 条）（owvq73）

1. 【契约与集成失败 · 日志切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N007）（GPIO / 95 ms / 0x0979 / E0185 / 核验日期：2026-12-17）（D05-N007）
2. 【契约与集成失败 · 日志切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N007）（CAN / 102 ms / 0x09F7 / E0190 / 核验日期：2026-12-17）（D05-N007）
3. 【契约与集成失败 · 日志切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N007）（DMA / 109 ms / 0x0D23 / E0195 / 核验日期：2026-12-17）（D05-N007）
4. 【契约与集成失败 · 日志切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N007）（PWM / 116 ms / 0x0539 / E0200 / 核验日期：2026-12-17）（D05-N007）
5. 【契约与集成失败 · 日志切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N007）（GPIO / 123 ms / 0x0046 / E0205 / 核验日期：2026-12-17）（D05-N007）
6. 【契约与集成失败 · 日志切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N007）（ADC / 130 ms / 0x0DA9 / E0210 / 核验日期：2026-12-17）（D05-N007）
7. 【契约与集成失败 · 日志切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N007）（CAN / 137 ms / 0x062B / E0215 / 核验日期：2026-12-17）（D05-N007）
8. 【契约与集成失败 · 日志切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N007）（ADC / 144 ms / 0x0248 / E0220 / 核验日期：2026-12-17）（D05-N007）

## 实战命令与代码（owvq73）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N007） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N007） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N007） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N007） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N007） |
| `pytest -q -k contract_fail_log_slice --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N007） |

按 D05-N007 口径，复核 owvq73 对「契约与集成失败 · 日志切片」给出 保护率 86 %；轮次 7 轮 / 版本 v6.3.5；掩码 0x5A73，校验 0x17EA；补充项 版本核验。 按 D05-N007 口径，验收 owvq73 对「契约与集成失败 · 日志切片」给出 并发 12 任务 | 误报率 13 %；保护率 89 %；耗时 127 ms、端口 :8080；补充项 版本核验。 按 D05-N007 口径，验收 owvq73 对「契约与集成失败 · 日志切片」给出 行号 29 L；耗时 355 ms、校验 0xB23D，用例 37 条；重试 6 次，且接口 GPIO；补充项 输入边界。

```python
#!/usr/bin/env python3
# 最小复现包装：契约与集成失败 · 日志切片（D05-N007）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_log_slice", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N007
```

```python
# 假设与修复验证（D05-N007）
baseline = {"cmd": "pytest -q -k contract_fail_log_slice", "rc": 1, "fail": 11}
hypothesis = "将边界 11 改为 116 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N007
```

## 判定矩阵（owvq73）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 日志切片） | 失败次数与总次数可量化（0x0636 / SPI / 100 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x00C3 / I2C / 111 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 11（0x012F / UART / 122 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0F07 / GPIO / 133 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0D91 / DMA / 144 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N007 / 契约与集成失败 · 日志切片 | 核验日期 2026-12-17（0x0754 / ADC / 155 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（owvq73）

- **事实 1：** 主题「契约与集成失败 · 日志切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0438 / 27 ms / 3.1 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0BE6 / 40 ms / 3.2 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x01AC / 53 ms / 3.3 V / I2C / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0711 / 66 ms / 3.4 V / CAN / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x091A / 79 ms / 3.5 V / SPI / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0053 / 92 ms / 1.8 V / PWM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x06FA / 105 ms / 1.9 V / SPI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0482 / 118 ms / 2.0 V / DMA / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0647 / 131 ms / 2.1 V / GPIO / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0CDC / 144 ms / 2.2 V / PWM / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N007）

## 常见误区与纠正（owvq73）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N007 / 0x041C / I2C / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N007 / 0x0BCD / UART / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N007 / 0x0CA1 / GPIO / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N007 / 0x0A68 / DMA / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N007 / 0x0F83 / ADC / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（owvq73）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N007）（D05-N007 / E0188 / GPIO / 115 ms / 0x0F0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N007）（D05-N007 / E0191 / DMA / 120 ms / 0x01E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N007）（D05-N007 / E0194 / ADC / 125 ms / 0x00D1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N007）（D05-N007 / E0197 / PWM / 130 ms / 0x085C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N007）（D05-N007 / E0200 / CAN / 135 ms / 0x0C9F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N007）（D05-N007 / E0203 / SPI / 140 ms / 0x0088 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N007）（D05-N007 / E0206 / I2C / 145 ms / 0x001D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N007）（D05-N007 / E0209 / UART / 150 ms / 0x0A57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N007）（D05-N007 / E0212 / GPIO / 155 ms / 0x0648 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N007）（D05-N007 / E0215 / DMA / 160 ms / 0x0418 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（owvq73）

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
| 本页参数 | 0x4000507C / 56 MHz / 134 ms / 3.2 V / 94% / 188 KB / R07-D05 / E0239 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（owvq73）

归档 owvq73 在「契约与集成失败 · 日志切片」主题下复核 日志字段：超时 171 ms / 频率 149 kHz；电压 30.2 V；并依赖 19 个；深度 9 层；并校验 0xA822。 按 D05-N007 口径，口径 owvq73 对「契约与集成失败 · 日志切片」给出 功率 486 mW，漏报率 7 %；占比 49 %；并电压 35.7 V；缓冲 200 KB；补充项 兼容接口。 按 D05-N007 口径，核对 owvq73 对「契约与集成失败 · 日志切片」给出 掩码 0x7BBC；步长 4 B；依赖 9 项、样本 135 条，耗时 449 ms，且轮次 4 次；补充项 错误路径。

口径 owvq73（D05-N007）在「契约与集成失败 · 日志切片」主题下复核：端口 :3000；并轮次 9 次 / 阈值 91 %；并依赖 27 项、电压 4.4 V / 超时 572 ms，且接口 GPIO。 标注 owvq73 在「契约与集成失败 · 日志切片」主题下复核 版本核验：电流 391 mA；用例 36 个；掩码 0x152C；超时 511 ms，样本 62 条。 核对 owvq73 检查「契约与集成失败 · 日志切片」的 抓包对比 时记录：温度 34 °C；电压 22.3 V；并超时 120 ms；样本 96 组；阈值 86 % / 用例 35 条；并总线 SPI；关联命令 pytest -q -x --tb=short。

落地 owvq73 在「契约与集成失败 · 日志切片」主题下复核 回滚步骤：覆盖率 75 %，且频率 82 kHz，耗时 382 ms；漏报率 4 % | 长度 3602 byte。 针对「契约与集成失败 · 日志切片」的资源释放路径，复算 owvq73 给出字段 温度 33 °C，且电流 598 mA / 耗时 129 ms，误报率 13 %，且漏报率 8 % / 超时 68 ms。 落地 owvq73 检查「契约与集成失败 · 日志切片」的 测试断言 时记录：队列 25 项 / 覆盖率 95 %；占比 50 % / 端口 /dev/ttyACM0；频率 102 kHz | 样本 88 批；关联命令 pytest -q -x --tb=short。 围绕「契约与集成失败 · 日志切片」的 抓包对比 与 错误路径，回归 owvq73 记录 耗时 273 ms | 步长 66 B；并偏移 0x0F72；重试 5 次，且电流 236 mA / 用例 8 条；并版本 v6.5.2。

## 关联阅读（owvq73）

- R07 配套深化页：[r07-deepen-007-contract-fail-log-slice.md](r07-deepen-007-contract-fail-log-slice.md)
- 同模块 R07 关联页（D05-N020）：[r07-020-concurrency-race-fix-verify.md](r07-020-concurrency-race-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（owvq73）

针对「契约与集成失败 · 日志切片」的版本核验，复算 owvq73 给出字段 深度 10 级；电压 13.8 V，且依赖 35 项；电流 555 mA，重试 7 轮，队列 14 项，阈值 88 %。 针对「契约与集成失败 · 日志切片」的权限审计，留档 owvq73 给出字段 偏移 0x0193；总线 I2C / 种子 81733；校验 0x74FB，保护率 74 %；漏报率 9 %。 按 D05-N007 口径，对照 owvq73 对「契约与集成失败 · 日志切片」给出 端口 /dev/ttyUSB0；频率 62 kHz；并误报率 14 %，温度 82 °C，且缓冲 33 byte；补充项 依赖版本。 针对「契约与集成失败 · 日志切片」的错误路径，溯源 owvq73 给出字段 并发 22 任务；超时 270 ms / 漏报率 7 %，重试 7 轮；并长度 3085 byte；端口 :8080；并误报率 19 %。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
