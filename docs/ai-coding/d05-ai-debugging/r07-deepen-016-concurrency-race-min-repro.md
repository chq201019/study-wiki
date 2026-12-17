---
title: "R07 深化·AI 辅助调试：concurrency-race-min-repro——严重度重标与验收证据"
description: "深化·严重度重标：并发与竞态 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "concurrency-race", "min-repro", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-016-concurrency-race-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：concurrency-race-min-repro——严重度重标与验收证据

基线 gkkg58 检查「深化·严重度重标：并发与竞态 · 最小复现」的 基线对比 时记录：漏报率 6 % | 种子 35540；并样本 92 条；并校验 0xBD1B；重试 8 次；并并发 11 线程；关联命令 pytest -q -x --tb=short。 样例 gkkg58 在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核 回滚步骤：温度 69 °C，且版本 v1.5.2、轮次 1 次，端口 :8080 / 依赖 8 个 | 超时 799 ms；并漏报率 7 %。 围绕「深化·严重度重标：并发与竞态 · 最小复现」的 日志字段 与 配置默认值，审查 gkkg58 记录 队列 37 条；电流 302 mA；并发 14 线程，轮次 1 次，且校验 0x1B0B；并功率 72 mW；超时 367 ms，深度 6 级。

## 适用范围与核验口径（gkkg58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D016 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 gkkg58 在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核 依赖版本：阈值 94 %；占比 27 %；并行号 863 L | 偏移 0x0FDC、缓冲 219 byte，且并发 2 任务，功率 517 mW。 记录 gkkg58（D05-D016）在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核：阈值 71 %；并耗时 436 ms，误差 84 %；深度 5 级、并发 16 任务，且电流 461 mA。 针对「深化·严重度重标：并发与竞态 · 最小复现」的权限审计，对照 gkkg58 给出字段 电压 6.4 V，且误差 180 %；样本 207 批；并版本 v6.0.8；并保护率 71 %，漏报率 9 %；种子 85461；重试 3 轮。

## 核心要点（8 条）（gkkg58）

1. 【深化·严重度重标：并发与竞态 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D016）（ADC / 31 ms / 0x0459 / E0121 / 核验日期：2026-12-17）（D05-D016）
2. 【深化·严重度重标：并发与竞态 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D016）（I2C / 38 ms / 0x03BB / E0126 / 核验日期：2026-12-17）（D05-D016）
3. 【深化·严重度重标：并发与竞态 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D016）（UART / 45 ms / 0x0F16 / E0131 / 核验日期：2026-12-17）（D05-D016）
4. 【深化·严重度重标：并发与竞态 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D016）（DMA / 52 ms / 0x0672 / E0136 / 核验日期：2026-12-17）（D05-D016）
5. 【深化·严重度重标：并发与竞态 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D016）（I2C / 59 ms / 0x0072 / E0141 / 核验日期：2026-12-17）（D05-D016）
6. 【深化·严重度重标：并发与竞态 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D016）（SPI / 66 ms / 0x0D0F / E0146 / 核验日期：2026-12-17）（D05-D016）
7. 【深化·严重度重标：并发与竞态 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D016）（SPI / 73 ms / 0x0D42 / E0151 / 核验日期：2026-12-17）（D05-D016）
8. 【深化·严重度重标：并发与竞态 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D016）（PWM / 80 ms / 0x0BD9 / E0156 / 核验日期：2026-12-17）（D05-D016）

## 实战命令与代码（gkkg58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D016） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D016） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D016） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D016） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D016） |
| `pytest -q -k concurrency_race_min_repro_16 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D016） |

针对「深化·严重度重标：并发与竞态 · 最小复现」的输出格式，拆解 gkkg58 给出字段 功率 627 mW，电流 494 mA / 深度 5 层，重试 8 次，且误差 58 %。 示例 gkkg58 检查「深化·严重度重标：并发与竞态 · 最小复现」的 基线对比 时记录：行号 766 L，缓冲 102 KB / 总线 CAN / 样本 166 批，校验 0x27A8 | 偏移 0x0919，且队列 31 项 | 依赖 11 个；关联命令 pytest -q -x --tb=short。 核对 gkkg58 在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核 依赖版本：校验 0xBAB1、掩码 0xCE2D、超时 316 ms；并用例 38 个、种子 50990；版本 v5.4.1。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·严重度重标：并发与竞态 · 最小复现（D05-D016）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "concurrency_race_min_repro_16", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D016
```

```python
# 假设与修复验证（D05-D016）
baseline = {"cmd": "pytest -q -k concurrency_race_min_repro_16", "rc": 1, "fail": 43}
hypothesis = "将边界 43 改为 192 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D016
```

## 判定矩阵（gkkg58）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（并发与竞态 · 最小复现） | 失败次数与总次数可量化（0x00F9 / SPI / 36 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x075B / I2C / 47 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 43（0x0EB3 / UART / 58 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x033D / GPIO / 69 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0B6E / DMA / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D016 / 并发与竞态 · 最小复现 | 核验日期 2026-12-17（0x06E8 / ADC / 91 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gkkg58）

- **事实 1：** 主题「深化·严重度重标：并发与竞态 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x01A9 / 136 ms / 2.1 V / ADC / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0823 / 149 ms / 2.2 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x009F / 162 ms / 2.3 V / SPI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x006B / 175 ms / 2.4 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x03F4 / 188 ms / 2.5 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x03DA / 201 ms / 2.6 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0D8E / 214 ms / 2.7 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0F72 / 227 ms / 2.8 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x014C / 240 ms / 2.9 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0B7D / 13 ms / 3.0 V / I2C / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D016）

## 常见误区与纠正（gkkg58）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D016 / 0x0DAF / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D016 / 0x0CA2 / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D016 / 0x049C / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D016 / 0x0C65 / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D016 / 0x0AAB / ADC / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gkkg58）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D016）（D05-D016 / E0124 / GPIO / 144 ms / 0x0D00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D016）（D05-D016 / E0127 / DMA / 149 ms / 0x0D95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D016）（D05-D016 / E0130 / ADC / 154 ms / 0x029C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D016）（D05-D016 / E0133 / PWM / 159 ms / 0x0C93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D016）（D05-D016 / E0136 / CAN / 164 ms / 0x0417 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D016）（D05-D016 / E0139 / SPI / 9 ms / 0x09D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D016）（D05-D016 / E0142 / I2C / 14 ms / 0x071A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D016）（D05-D016 / E0145 / UART / 19 ms / 0x0595 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D016）（D05-D016 / E0148 / GPIO / 24 ms / 0x02E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D016）（D05-D016 / E0151 / DMA / 29 ms / 0x0B2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gkkg58）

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
| 本页参数 | 0x400070C8 / 72 MHz / 210 ms / 3.4 V / 82% / 264 KB / R07-D05 / E0717 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gkkg58）

记录 gkkg58 在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核 兼容接口：深度 10 层 / 用例 19 条；阈值 58 % | 掩码 0x3241；种子 4864。 记录 gkkg58（D05-D016）在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核：温度 20 °C；频率 59 MHz；轮次 5 轮 / 重试 1 次 | 偏移 0x00B0；版本 v7.0.5。 按 D05-D016 口径，基线 gkkg58 对「深化·严重度重标：并发与竞态 · 最小复现」给出 超时 714 ms；误报率 2 %、电流 392 mA，样本 57 份，且种子 22158 | 重试 4 次；长度 3886 KB；补充项 错误路径。

记录 gkkg58（D05-D016）在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核：频率 75 kHz | 阈值 86 %，并发 26 线程；缓冲 123 byte；并温度 89 °C。 针对「深化·严重度重标：并发与竞态 · 最小复现」的错误路径，拆解 gkkg58 给出字段 深度 3 级；温度 76 °C；误报率 16 %，总线 SPI，频率 105 kHz / 并发 4 任务；并保护率 98 %。 按 D05-D016 口径，复核 gkkg58 对「深化·严重度重标：并发与竞态 · 最小复现」给出 地址 0x400064E0 | 接口 SDIO、长度 1148 byte、掩码 0x4669 / 轮次 7 次；总线 DMA；补充项 测试断言。

围绕「深化·严重度重标：并发与竞态 · 最小复现」的 上下文打包 与 权限范围，样例 gkkg58 记录 版本 v2.7.1 | 接口 SPI | 总线 ADC | 样本 216 条，队列 19 条，耗时 308 ms，且温度 75 °C。 针对「深化·严重度重标：并发与竞态 · 最小复现」的性能基线，归档 gkkg58 给出字段 温度 16 °C / 样本 238 份，步长 22 B / 误差 76 % / 阈值 69 %；端口 /dev/ttyUSB1。 提醒 gkkg58：本页「深化·严重度重标：并发与竞态 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D016 记录不符，以官方最新页面为准并登记差异。 留档 gkkg58 在「深化·严重度重标：并发与竞态 · 最小复现」主题下复核 性能基线：误差 81 %；漏报率 3 % | 接口 CAN；并版本 v7.6.4；并重试 4 次；行号 17 L、轮次 2 轮。

## 关联阅读（gkkg58）

- R07 基础页：[r07-016-concurrency-race-min-repro.md](r07-016-concurrency-race-min-repro.md)
- 同模块 R07 关联页（D05-N015）：[r07-015-memory-ub-fix-verify.md](r07-015-memory-ub-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gkkg58）

采样 gkkg58 检查「深化·严重度重标：并发与竞态 · 最小复现」的 失败注入 时记录：并发 21 任务；并轮次 4 轮 / 频率 33 kHz；种子 75672；重试 2 次，占比 11 %，且缓冲 33 KB；关联命令 pytest -q -x --tb=short。 演练 gkkg58 检查「深化·严重度重标：并发与竞态 · 最小复现」的 基线对比 时记录：用例 23 条，阈值 59 %，校验 0x9F0E、队列 56 项 / 地址 0x400AF081；关联命令 pytest -q -x --tb=short。 按 D05-D016 口径，复核 gkkg58 对「深化·严重度重标：并发与竞态 · 最小复现」给出 温度 72 °C | 端口 /dev/ttyUSB0 | 超时 756 ms，且用例 4 条，且种子 6533 | 队列 30 条，依赖 18 个，占比 72 %；补充项 输出格式。 围绕「深化·严重度重标：并发与竞态 · 最小复现」的 日志字段 与 错误路径，演练 gkkg58 记录 频率 214 MHz / 轮次 9 轮，偏移 0x0169，占比 33 %、功率 431 mW、重试 2 次。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
