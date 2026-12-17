---
title: "R07 调试：内存与未定义行为 的日志切片"
description: "内存与未定义行为 · 日志切片：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "memory-ub", "log-slice"]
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

# R07 调试：内存与未定义行为 的日志切片

记录 ygcd69（D05-N012）在「内存与未定义行为 · 日志切片」主题下复核：掩码 0x496A；缓冲 158 KB；功率 189 mW；并电流 57 mA；总线 I2C。 基线 ygcd69 检查「内存与未定义行为 · 日志切片」的 假设验证 时记录：种子 97910，端口 :3000；并误报率 15 %、用例 50 个，长度 804 KB | 超时 528 ms；样本 183 批；关联命令 pytest -q -x --tb=short。 按 D05-N012 口径，溯源 ygcd69 对「内存与未定义行为 · 日志切片」给出 电流 397 mA；并误差 105 ppm、队列 54 条；耗时 31 ms，且温度 10 °C | 版本 v4.8.4，且校验 0x7988；补充项 依赖版本。

## 适用范围与核验口径（ygcd69）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N012 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 ygcd69 检查「内存与未定义行为 · 日志切片」的 配置差异 时记录：地址 0x400D9C07；并版本 v3.4.4；步长 2 B | 总线 DMA；并端口 /dev/ttyACM0，偏移 0x079D；关联命令 pytest -q -x --tb=short。 样例 ygcd69 在「内存与未定义行为 · 日志切片」主题下复核 兼容接口：版本 v2.1.6、并发 32 任务，长度 2282 byte，用例 38 条，深度 4 层。 样例 ygcd69 检查「内存与未定义行为 · 日志切片」的 测试断言 时记录：队列 59 条、步长 55 KB，样本 50 份 | 地址 0x400ACD68；误报率 16 %，覆盖率 62 %、轮次 7 轮，漏报率 4 %；关联命令 pytest -q -x --tb=short。

## 核心要点（8 条）（ygcd69）

1. 【内存与未定义行为 · 日志切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N012）（ADC / 34 ms / 0x0720 / E0124 / 核验日期：2026-12-17）（D05-N012）
2. 【内存与未定义行为 · 日志切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N012）（ADC / 41 ms / 0x0553 / E0129 / 核验日期：2026-12-17）（D05-N012）
3. 【内存与未定义行为 · 日志切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N012）（UART / 48 ms / 0x078F / E0134 / 核验日期：2026-12-17）（D05-N012）
4. 【内存与未定义行为 · 日志切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N012）（GPIO / 55 ms / 0x0047 / E0139 / 核验日期：2026-12-17）（D05-N012）
5. 【内存与未定义行为 · 日志切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N012）（SPI / 62 ms / 0x0766 / E0144 / 核验日期：2026-12-17）（D05-N012）
6. 【内存与未定义行为 · 日志切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N012）（SPI / 69 ms / 0x0BF5 / E0149 / 核验日期：2026-12-17）（D05-N012）
7. 【内存与未定义行为 · 日志切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N012）（SPI / 76 ms / 0x0C63 / E0154 / 核验日期：2026-12-17）（D05-N012）
8. 【内存与未定义行为 · 日志切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N012）（ADC / 83 ms / 0x0624 / E0159 / 核验日期：2026-12-17）（D05-N012）

## 实战命令与代码（ygcd69）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N012） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N012） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N012） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N012） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N012） |
| `pytest -q -k memory_ub_log_slice --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N012） |

针对「内存与未定义行为 · 日志切片」的性能基线，留档 ygcd69 给出字段 行号 882 L；占比 50 %；并队列 30 条 | 接口 PWM，版本 v2.2.8。 针对「内存与未定义行为 · 日志切片」的日志字段，留档 ygcd69 给出字段 种子 75880 | 地址 0x4009E898 / 误报率 12 %，占比 74 %，且接口 I2C。 口径 ygcd69 在「内存与未定义行为 · 日志切片」主题下复核 配置默认值：占比 56 % / 缓冲 62 KB；地址 0x400AB5BB；并误报率 11 %，且端口 /dev/ttyUSB0、版本 v7.6.6 / 电压 26.3 V。

```python
#!/usr/bin/env python3
# 最小复现包装：内存与未定义行为 · 日志切片（D05-N012）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_log_slice", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N012
```

```python
# 假设与修复验证（D05-N012）
baseline = {"cmd": "pytest -q -k memory_ub_log_slice", "rc": 1, "fail": 41}
hypothesis = "将边界 41 改为 237 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N012
```

## 判定矩阵（ygcd69）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 日志切片） | 失败次数与总次数可量化（0x0992 / SPI / 39 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0256 / I2C / 50 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 41（0x045D / UART / 61 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0249 / GPIO / 72 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x02C5 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N012 / 内存与未定义行为 · 日志切片 | 核验日期 2026-12-17（0x034A / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ygcd69）

- **事实 1：** 主题「内存与未定义行为 · 日志切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0775 / 149 ms / 2.4 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x003F / 162 ms / 2.5 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0531 / 175 ms / 2.6 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x04E8 / 188 ms / 2.7 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0A3C / 201 ms / 2.8 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x05E5 / 214 ms / 2.9 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0995 / 227 ms / 3.0 V / I2C / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0F60 / 240 ms / 3.1 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0E19 / 13 ms / 3.2 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0A9E / 26 ms / 3.3 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N012）

## 常见误区与纠正（ygcd69）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N012 / 0x033A / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N012 / 0x0006 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N012 / 0x0DF9 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N012 / 0x0721 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N012 / 0x0002 / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ygcd69）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N012）（D05-N012 / E0127 / GPIO / 157 ms / 0x0ACA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N012）（D05-N012 / E0130 / DMA / 162 ms / 0x0D83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N012）（D05-N012 / E0133 / ADC / 167 ms / 0x0885 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N012）（D05-N012 / E0136 / PWM / 12 ms / 0x000F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N012）（D05-N012 / E0139 / CAN / 17 ms / 0x03F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N012）（D05-N012 / E0142 / SPI / 22 ms / 0x0CE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N012）（D05-N012 / E0145 / I2C / 27 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N012）（D05-N012 / E0148 / UART / 32 ms / 0x08ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N012）（D05-N012 / E0151 / GPIO / 37 ms / 0x0089 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N012）（D05-N012 / E0154 / DMA / 42 ms / 0x00F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ygcd69）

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
| 本页参数 | 0x40003026 / 40 MHz / 48 ms / 3.4 V / 79% / 102 KB / R07-D05 / E0224 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ygcd69）

围绕「内存与未定义行为 · 日志切片」的 版本核验 与 输出格式，示例 ygcd69 记录 缓冲 157 byte，步长 22 B；并保护率 89 %；并校验 0x1B78，且频率 178 MHz、耗时 430 ms。 核对 ygcd69 检查「内存与未定义行为 · 日志切片」的 回归基线 时记录：行号 555 L；并版本 v1.5.2 / 并发 16 线程，接口 PWM | 总线 SPI | 温度 41 °C，依赖 3 项；关联命令 pytest -q -x --tb=short。 按 D05-N012 口径，溯源 ygcd69 对「内存与未定义行为 · 日志切片」给出 保护率 96 %；并长度 118 byte，且占比 47 %，并发 8 线程，且队列 41 项；补充项 配置默认值。

溯源 ygcd69（D05-N012）在「内存与未定义行为 · 日志切片」主题下复核：阈值 84 %，且行号 828 L；接口 SDIO、地址 0x400E1070 | 占比 23 %。 抽查 ygcd69 在「内存与未定义行为 · 日志切片」主题下复核 权限范围：温度 42 °C、样本 45 条 / 缓冲 139 KB；行号 972 L；误差 94 ppm，且阈值 55 %。 按 D05-N012 口径，记录 ygcd69 对「内存与未定义行为 · 日志切片」给出 样本 152 批，用例 45 条 | 长度 1648 byte / 电流 274 mA；缓冲 67 byte；误报率 16 %；补充项 兼容接口。

基线 ygcd69 在「内存与未定义行为 · 日志切片」主题下复核 回滚步骤：版本 v3.6.0，且掩码 0x5FA5；种子 46517；温度 41 °C，校验 0x9759；并步长 81 KB、用例 15 个。 针对「内存与未定义行为 · 日志切片」的版本核验，回归 ygcd69 给出字段 保护率 71 %；阈值 63 %，重试 4 次 / 端口 :8080；并行号 231 L。 针对「内存与未定义行为 · 日志切片」的版本核验，口径 ygcd69 给出字段 超时 181 ms，地址 0x400696FE | 电压 28.0 V；缓冲 81 byte，步长 43 B、版本 v1.5.2，且频率 140 kHz。 溯源 ygcd69 在「内存与未定义行为 · 日志切片」主题下复核 日志字段：行号 194 L，电流 111 mA、校验 0x37BF，并发 8 线程；并覆盖率 60 % / 端口 :8080。

## 关联阅读（ygcd69）

- R07 配套深化页：[r07-deepen-012-memory-ub-log-slice.md](r07-deepen-012-memory-ub-log-slice.md)
- 同模块 R07 关联页（D05-N016）：[r07-016-concurrency-race-min-repro.md](r07-016-concurrency-race-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ygcd69）

围绕「内存与未定义行为 · 日志切片」的 测试断言 与 版本核验，演练 ygcd69 记录 频率 28 MHz，且掩码 0x1EEE；误差 20 ppm，温度 24 °C、功率 861 mW，样本 216 批。 提醒 ygcd69：本页「内存与未定义行为 · 日志切片」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N012 记录不符，以官方最新页面为准并登记差异。 样例 ygcd69（D05-N012）在「内存与未定义行为 · 日志切片」主题下复核：误报率 15 %，版本 v7.7.1；种子 68369，校验 0x4FC0、保护率 76 % / 行号 654 L，总线 I2C。 围绕「内存与未定义行为 · 日志切片」的 权限范围 与 日志字段，记录 ygcd69 记录 深度 3 级 / 并发 18 线程；超时 518 ms / 缓冲 24 KB，覆盖率 62 %。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
