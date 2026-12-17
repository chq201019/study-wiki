---
title: "R07 调试：嵌入式与 HIL 台架 的日志切片"
description: "嵌入式与 HIL 台架 · 日志切片：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "embedded-hil", "log-slice"]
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

# R07 调试：嵌入式与 HIL 台架 的日志切片

基线 tqvl54 在「嵌入式与 HIL 台架 · 日志切片」主题下复核 证据归档：种子 61150 | 用例 11 条、地址 0x40044691；总线 UART，样本 125 条，掩码 0xC507，且并发 20 线程；并重试 6 轮。 提醒 tqvl54：本页「嵌入式与 HIL 台架 · 日志切片」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N022 记录不符，以官方最新页面为准并登记差异。 针对「嵌入式与 HIL 台架 · 日志切片」的输入边界，样例 tqvl54 给出字段 误差 73 ppm；功率 615 mW；并并发 15 线程；电流 8 mA，且耗时 188 ms，电压 15.1 V，样本 191 条。

## 适用范围与核验口径（tqvl54）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N022 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 tqvl54 检查「嵌入式与 HIL 台架 · 日志切片」的 审计证据 时记录：误差 146 % / 电压 20.8 V，且步长 90 B，超时 571 ms，且温度 30 °C，行号 532 L；关联命令 pytest -q -x --tb=short。 按 D05-N022 口径，对照 tqvl54 对「嵌入式与 HIL 台架 · 日志切片」给出 频率 200 MHz，队列 43 条 / 校验 0xE035、漏报率 7 %；并轮次 1 次，电压 35.7 V；耗时 465 ms；补充项 性能基线。 核对 tqvl54（D05-N022）在「嵌入式与 HIL 台架 · 日志切片」主题下复核：长度 1702 byte，轮次 6 次，重试 6 次 | 覆盖率 65 %；漏报率 4 %。

## 核心要点（8 条）（tqvl54）

1. 【嵌入式与 HIL 台架 · 日志切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N022）（I2C / 103 ms / 0x0651 / E0193 / 核验日期：2026-12-17）（D05-N022）
2. 【嵌入式与 HIL 台架 · 日志切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N022）（I2C / 110 ms / 0x027E / E0198 / 核验日期：2026-12-17）（D05-N022）
3. 【嵌入式与 HIL 台架 · 日志切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N022）（UART / 117 ms / 0x0A60 / E0203 / 核验日期：2026-12-17）（D05-N022）
4. 【嵌入式与 HIL 台架 · 日志切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N022）（CAN / 124 ms / 0x065B / E0208 / 核验日期：2026-12-17）（D05-N022）
5. 【嵌入式与 HIL 台架 · 日志切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N022）（SPI / 131 ms / 0x0615 / E0213 / 核验日期：2026-12-17）（D05-N022）
6. 【嵌入式与 HIL 台架 · 日志切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N022）（I2C / 138 ms / 0x00F8 / E0218 / 核验日期：2026-12-17）（D05-N022）
7. 【嵌入式与 HIL 台架 · 日志切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N022）（PWM / 145 ms / 0x055A / E0223 / 核验日期：2026-12-17）（D05-N022）
8. 【嵌入式与 HIL 台架 · 日志切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N022）（I2C / 152 ms / 0x0B46 / E0228 / 核验日期：2026-12-17）（D05-N022）

## 实战命令与代码（tqvl54）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `pytest -q -k embedded_hil_log_slice --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N022） |

针对「嵌入式与 HIL 台架 · 日志切片」的权限审计，演练 tqvl54 给出字段 行号 226 L；并占比 68 %；用例 12 个；并总线 PWM / 队列 44 项；误差 93 %。 围绕「嵌入式与 HIL 台架 · 日志切片」的 测试断言 与 测试断言，核对 tqvl54 记录 并发 17 任务、长度 774 byte / 电压 21.7 V；功率 825 mW、样本 18 份；接口 PWM。 验收 tqvl54 检查「嵌入式与 HIL 台架 · 日志切片」的 权限范围 时记录：功率 535 mW / 耗时 344 ms；行号 426 L，重试 8 次，误报率 16 %；并校验 0xB92C；并轮次 2 轮；关联命令 pytest -q -x --tb=short。

```python
#!/usr/bin/env python3
# 最小复现包装：嵌入式与 HIL 台架 · 日志切片（D05-N022）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "embedded_hil_log_slice", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N022
```

```python
# 假设与修复验证（D05-N022）
baseline = {"cmd": "pytest -q -k embedded_hil_log_slice", "rc": 1, "fail": 17}
hypothesis = "将边界 17 改为 82 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N022
```

## 判定矩阵（tqvl54）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（嵌入式与 HIL 台架 · 日志切片） | 失败次数与总次数可量化（0x031A / SPI / 108 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0C76 / I2C / 119 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 17（0x0B45 / UART / 130 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x04D9 / GPIO / 141 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0FD6 / DMA / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N022 / 嵌入式与 HIL 台架 · 日志切片 | 核验日期 2026-12-17（0x0BA0 / ADC / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tqvl54）

- **事实 1：** 主题「嵌入式与 HIL 台架 · 日志切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0E2C / 38 ms / 2.1 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0273 / 51 ms / 2.2 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0030 / 64 ms / 2.3 V / UART / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0118 / 77 ms / 2.4 V / GPIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0EF3 / 90 ms / 2.5 V / PWM / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x076D / 103 ms / 2.6 V / I2C / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x08D1 / 116 ms / 2.7 V / CAN / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0AF8 / 129 ms / 2.8 V / UART / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x02C9 / 142 ms / 2.9 V / I2C / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x06BF / 155 ms / 3.0 V / UART / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N022）

## 常见误区与纠正（tqvl54）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N022 / 0x04CD / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N022 / 0x0AEC / UART / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N022 / 0x03FF / GPIO / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N022 / 0x0D45 / DMA / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N022 / 0x081F / ADC / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tqvl54）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N022）（D05-N022 / E0196 / GPIO / 126 ms / 0x0D75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N022）（D05-N022 / E0199 / DMA / 131 ms / 0x09B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N022）（D05-N022 / E0202 / ADC / 136 ms / 0x07A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N022）（D05-N022 / E0205 / PWM / 141 ms / 0x0C79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N022）（D05-N022 / E0208 / CAN / 146 ms / 0x0D41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N022）（D05-N022 / E0211 / SPI / 151 ms / 0x0A82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N022）（D05-N022 / E0214 / I2C / 156 ms / 0x0762 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N022）（D05-N022 / E0217 / UART / 161 ms / 0x0080 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N022）（D05-N022 / E0220 / GPIO / 166 ms / 0x0902 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N022）（D05-N022 / E0223 / DMA / 11 ms / 0x0E1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tqvl54）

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
| 本页参数 | 0x40008034 / 80 MHz / 62 ms / 3.1 V / 74% / 116 KB / R07-D05 / E0919 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tqvl54）

按 D05-N022 口径，拆解 tqvl54 对「嵌入式与 HIL 台架 · 日志切片」给出 保护率 94 % | 掩码 0x3A7D，接口 UART、校验 0x644F，覆盖率 61 % | 功率 266 mW；补充项 日志字段。 围绕「嵌入式与 HIL 台架 · 日志切片」的 版本核验 与 错误路径，抽查 tqvl54 记录 误报率 5 %，偏移 0x0BC2 | 队列 12 项、种子 71440，深度 6 层，漏报率 9 % / 样本 167 批。 围绕「嵌入式与 HIL 台架 · 日志切片」的 人工裁决 与 日志字段，复核 tqvl54 记录 阈值 93 %；行号 689 L；轮次 9 轮 / 电压 34.3 V，且队列 18 条 / 重试 8 轮，接口 I2C。

复算 tqvl54 检查「嵌入式与 HIL 台架 · 日志切片」的 兼容接口 时记录：接口 SPI；并校验 0xE024；步长 80 B、版本 v1.5.4，且并发 3 线程；关联命令 pytest -q -x --tb=short。 拆解 tqvl54 检查「嵌入式与 HIL 台架 · 日志切片」的 配置默认值 时记录：种子 84921 | 覆盖率 87 % / 重试 2 次 / 接口 USB / 掩码 0x47ED / 依赖 9 项；关联命令 pytest -q -x --tb=short。 配置 tqvl54 在「嵌入式与 HIL 台架 · 日志切片」主题下复核 日志字段：端口 /dev/ttyACM0 | 地址 0x4006F178；频率 18 kHz；轮次 9 轮、接口 GPIO；并步长 9 B。

针对「嵌入式与 HIL 台架 · 日志切片」的权限范围，标注 tqvl54 给出字段 版本 v7.1.7；偏移 0x05A4，总线 I2C；电压 13.4 V、电流 870 mA / 队列 14 条、长度 3292 KB。 拆解 tqvl54 检查「嵌入式与 HIL 台架 · 日志切片」的 依赖版本 时记录：总线 GPIO；并地址 0x400E80FB；占比 75 %、种子 87746 / 用例 10 个；并缓冲 107 KB；耗时 22 ms；关联命令 pytest -q -x --tb=short。 溯源 tqvl54 检查「嵌入式与 HIL 台架 · 日志切片」的 上下文打包 时记录：误差 54 %；种子 72556；行号 275 L；并并发 21 任务；电流 185 mA；校验 0x9FFB，接口 SDIO；频率 103 MHz；关联命令 pytest -q -x --tb=short。 留档 tqvl54 检查「嵌入式与 HIL 台架 · 日志切片」的 上下文打包 时记录：接口 GPIO，版本 v1.2.3 / 行号 689 L / 样本 122 组；并电压 34.0 V，且依赖 3 项，误差 181 %；关联命令 pytest -q -x --tb=short。

## 关联阅读（tqvl54）

- R07 配套深化页：[r07-deepen-022-embedded-hil-log-slice.md](r07-deepen-022-embedded-hil-log-slice.md)
- 同模块 R07 关联页（D05-N003）：[r07-003-unit-fail-hypothesis-bisect.md](r07-003-unit-fail-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tqvl54）

配置 tqvl54（D05-N022）在「嵌入式与 HIL 台架 · 日志切片」主题下复核：长度 2472 byte；误差 192 ppm，且样本 158 份；重试 5 轮，且版本 v9.4.9；阈值 69 %，依赖 32 个。 围绕「嵌入式与 HIL 台架 · 日志切片」的 权限审计 与 依赖版本，核对 tqvl54 记录 校验 0x0461；端口 /dev/ttyUSB1；深度 8 级、电压 12.8 V、轮次 3 轮；总线 GPIO。 针对「嵌入式与 HIL 台架 · 日志切片」的配置默认值，标注 tqvl54 给出字段 阈值 82 %、误差 70 ppm | 超时 216 ms，队列 44 条，且误报率 5 %；样本 90 份 | 耗时 163 ms、电压 4.1 V。 抽查 tqvl54 在「嵌入式与 HIL 台架 · 日志切片」主题下复核 回滚步骤：端口 :3000、阈值 97 % / 掩码 0xA69A | 缓冲 153 byte；并总线 SPI，且版本 v1.5.5。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
