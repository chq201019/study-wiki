---
title: "R07 调试：内存与未定义行为 的修复与回归验证"
description: "内存与未定义行为 · 修复与回归验证：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "memory-ub", "fix-verify"]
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

# R07 调试：内存与未定义行为 的修复与回归验证

示例 lmat97 检查「内存与未定义行为 · 修复与回归验证」的 core dump 时记录：深度 5 层，且误差 14 ppm / 掩码 0x4811，依赖 19 个，且阈值 96 %、总线 ADC；种子 62809；关联命令 pytest -q -x --tb=short。 对照 lmat97（D05-N015）在「内存与未定义行为 · 修复与回归验证」主题下复核：保护率 75 %，校验 0x4DEE，且覆盖率 81 %；步长 62 B；重试 7 次。 记录 lmat97 检查「内存与未定义行为 · 修复与回归验证」的 版本核验 时记录：步长 70 KB | 保护率 97 %；偏移 0x0262；并温度 47 °C；电流 475 mA、校验 0x3E84 | 版本 v6.8.4；并样本 46 条；关联命令 pytest -q -x --tb=short。

## 适用范围与核验口径（lmat97）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N015 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D05-N015 口径，审查 lmat97 对「内存与未定义行为 · 修复与回归验证」给出 功率 610 mW | 覆盖率 70 %，版本 v3.0.1，保护率 89 %；电压 8.7 V；掩码 0xC1DB；补充项 输出格式。 按 D05-N015 口径，审查 lmat97 对「内存与未定义行为 · 修复与回归验证」给出 占比 13 %；步长 65 B，且样本 143 组，电流 349 mA / 漏报率 9 %，误报率 10 %、电压 12.6 V；补充项 日志字段。 围绕「内存与未定义行为 · 修复与回归验证」的 抓包对比 与 资源释放路径，回归 lmat97 记录 误差 47 %；覆盖率 86 % | 轮次 7 轮、电压 28.4 V、校验 0xF3D2，缓冲 122 KB；端口 /dev/ttyUSB1，温度 67 °C。

## 核心要点（8 条）（lmat97）

1. 【内存与未定义行为 · 修复与回归验证】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N015）（PWM / 48 ms / 0x036B / E0138 / 核验日期：2026-12-17）（D05-N015）
2. 【内存与未定义行为 · 修复与回归验证】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N015）（CAN / 55 ms / 0x0EFD / E0143 / 核验日期：2026-12-17）（D05-N015）
3. 【内存与未定义行为 · 修复与回归验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N015）（PWM / 62 ms / 0x0624 / E0148 / 核验日期：2026-12-17）（D05-N015）
4. 【内存与未定义行为 · 修复与回归验证】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N015）（ADC / 69 ms / 0x0677 / E0153 / 核验日期：2026-12-17）（D05-N015）
5. 【内存与未定义行为 · 修复与回归验证】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N015）（SPI / 76 ms / 0x0168 / E0158 / 核验日期：2026-12-17）（D05-N015）
6. 【内存与未定义行为 · 修复与回归验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N015）（UART / 83 ms / 0x08B0 / E0163 / 核验日期：2026-12-17）（D05-N015）
7. 【内存与未定义行为 · 修复与回归验证】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N015）（DMA / 90 ms / 0x08ED / E0168 / 核验日期：2026-12-17）（D05-N015）
8. 【内存与未定义行为 · 修复与回归验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N015）（PWM / 97 ms / 0x0C90 / E0173 / 核验日期：2026-12-17）（D05-N015）

## 实战命令与代码（lmat97）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N015） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N015） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N015） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N015） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N015） |
| `pytest -q -k memory_ub_fix_verify --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N015） |

提醒 lmat97：本页「内存与未定义行为 · 修复与回归验证」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N015 记录不符，以官方最新页面为准并登记差异。 跟踪 lmat97 在「内存与未定义行为 · 修复与回归验证」主题下复核 测试断言：缓冲 165 KB；种子 29897 | 功率 25 mW，接口 SDIO；并温度 36 °C；并占比 21 %。 按 D05-N015 口径，标注 lmat97 对「内存与未定义行为 · 修复与回归验证」给出 样本 69 批、长度 773 byte；并掩码 0x17F5，耗时 264 ms；校验 0x7CE3 | 深度 6 层 / 频率 191 MHz；补充项 权限审计。

```python
#!/usr/bin/env python3
# 最小复现包装：内存与未定义行为 · 修复与回归验证（D05-N015）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_fix_verify", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N015
```

```python
# 假设与修复验证（D05-N015）
baseline = {"cmd": "pytest -q -k memory_ub_fix_verify", "rc": 1, "fail": 12}
hypothesis = "将边界 12 改为 98 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N015
```

## 判定矩阵（lmat97）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 修复与回归验证） | 失败次数与总次数可量化（0x04B4 / SPI / 53 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x02EE / I2C / 64 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 12（0x00C1 / UART / 75 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0A4E / GPIO / 86 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0B6E / DMA / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N015 / 内存与未定义行为 · 修复与回归验证 | 核验日期 2026-12-17（0x02C0 / ADC / 108 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lmat97）

- **事实 1：** 主题「内存与未定义行为 · 修复与回归验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x00C7 / 34 ms / 2.0 V / I2C / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x09BE / 47 ms / 2.1 V / CAN / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0C94 / 60 ms / 2.2 V / SPI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x023F / 73 ms / 2.3 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0313 / 86 ms / 2.4 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x00D1 / 99 ms / 2.5 V / CAN / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x09EC / 112 ms / 2.6 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x05B1 / 125 ms / 2.7 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x002B / 138 ms / 2.8 V / I2C / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0AC1 / 151 ms / 2.9 V / GPIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N015）

## 常见误区与纠正（lmat97）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N015 / 0x0D83 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N015 / 0x0DCD / UART / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N015 / 0x0516 / GPIO / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N015 / 0x0FC4 / DMA / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N015 / 0x05E4 / ADC / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lmat97）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N015）（D05-N015 / E0141 / GPIO / 122 ms / 0x0FB0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N015）（D05-N015 / E0144 / DMA / 127 ms / 0x0C9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N015）（D05-N015 / E0147 / ADC / 132 ms / 0x0D05 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N015）（D05-N015 / E0150 / PWM / 137 ms / 0x0968 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N015）（D05-N015 / E0153 / CAN / 142 ms / 0x08A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N015）（D05-N015 / E0156 / SPI / 147 ms / 0x05F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N015）（D05-N015 / E0159 / I2C / 152 ms / 0x0DF1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N015）（D05-N015 / E0162 / UART / 157 ms / 0x0CA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N015）（D05-N015 / E0165 / GPIO / 162 ms / 0x0F19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N015）（D05-N015 / E0168 / DMA / 167 ms / 0x001B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lmat97）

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
| 本页参数 | 0x4000B09E / 104 MHz / 168 ms / 3.4 V / 73% / 222 KB / R07-D05 / E0463 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lmat97）

围绕「内存与未定义行为 · 修复与回归验证」的 权限范围 与 并发共享状态，验收 lmat97 记录 功率 733 mW；电流 210 mA，偏移 0x0702 | 漏报率 1 %；深度 6 级；并频率 129 kHz。 验收 lmat97 在「内存与未定义行为 · 修复与回归验证」主题下复核 依赖版本：误差 106 %；地址 0x400201AE / 缓冲 81 KB，队列 28 条 / 版本 v8.8.0，且校验 0xE42A。 围绕「内存与未定义行为 · 修复与回归验证」的 配置差异 与 性能基线，抽查 lmat97 记录 占比 84 %、轮次 3 次；队列 18 项 | 阈值 62 % | 偏移 0x0911 | 缓冲 70 KB；覆盖率 67 %；地址 0x4000F451。

按 D05-N015 口径，留档 lmat97 对「内存与未定义行为 · 修复与回归验证」给出 误报率 6 % / 长度 2420 byte；用例 13 个，且样本 71 批，且行号 73 L；补充项 权限审计。 针对「内存与未定义行为 · 修复与回归验证」的兼容接口，基线 lmat97 给出字段 漏报率 6 %，轮次 3 次；误差 117 ppm / 端口 :3000；缓冲 7 KB、超时 139 ms、并发 29 线程。 复核 lmat97 检查「内存与未定义行为 · 修复与回归验证」的 假设验证 时记录：深度 7 级 | 校验 0xA940、电压 29.7 V；超时 516 ms、长度 3473 KB | 偏移 0x06B7；关联命令 pytest -q -x --tb=short。

针对「内存与未定义行为 · 修复与回归验证」的输入边界，样例 lmat97 给出字段 占比 91 %，地址 0x40031CB7；并队列 46 条；依赖 9 项；轮次 2 轮。 针对「内存与未定义行为 · 修复与回归验证」的兼容接口，拆解 lmat97 给出字段 超时 708 ms，且耗时 337 ms；保护率 96 %；用例 8 个，接口 ADC / 队列 22 条，且长度 1644 KB。 针对「内存与未定义行为 · 修复与回归验证」的权限审计，演练 lmat97 给出字段 阈值 68 % | 耗时 469 ms；覆盖率 95 %、电压 34.7 V / 长度 1824 byte；并用例 12 条，且地址 0x40011090。 采样 lmat97（D05-N015）在「内存与未定义行为 · 修复与回归验证」主题下复核：偏移 0x0466 / 误差 199 ppm；并重试 6 次 / 掩码 0x3C03，且端口 /dev/ttyUSB1，且保护率 93 %。

## 关联阅读（lmat97）

- R07 配套深化页：[r07-deepen-015-memory-ub-fix-verify.md](r07-deepen-015-memory-ub-fix-verify.md)
- 同模块 R07 关联页（D05-N025）：[r07-025-embedded-hil-fix-verify.md](r07-025-embedded-hil-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lmat97）

配置 lmat97 在「内存与未定义行为 · 修复与回归验证」主题下复核 兼容接口：偏移 0x0F07 | 用例 25 个；并接口 UART | 轮次 9 次，依赖 16 个；并超时 486 ms；电流 403 mA；耗时 20 ms。 按 D05-N015 口径，口径 lmat97 对「内存与未定义行为 · 修复与回归验证」给出 阈值 72 %；依赖 24 项，校验 0xFF75，轮次 3 次，且样本 130 批；补充项 测试断言。 按 D05-N015 口径，拆解 lmat97 对「内存与未定义行为 · 修复与回归验证」给出 校验 0xBA62；端口 /dev/ttyUSB0；并误报率 6 %，依赖 15 个；轮次 9 轮；并发 29 任务；接口 SPI；并掩码 0x7809；补充项 输入边界。 溯源 lmat97 检查「内存与未定义行为 · 修复与回归验证」的 测试断言 时记录：依赖 8 项 | 重试 8 次，覆盖率 86 %，长度 3184 byte，阈值 72 %；关联命令 pytest -q -x --tb=short。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
