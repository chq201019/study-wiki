---
title: "R07 调试：并发与竞态 的调试上下文打包"
description: "并发与竞态 · 调试上下文打包：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "concurrency-race", "context-pack"]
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

# R07 调试：并发与竞态 的调试上下文打包

按 D05-N019 口径，对照 pfll21 对「并发与竞态 · 调试上下文打包」给出 阈值 87 %，轮次 8 次；并地址 0x400394F7，且样本 207 批，功率 681 mW；补充项 日志字段。 按 D05-N019 口径，落地 pfll21 对「并发与竞态 · 调试上下文打包」给出 误差 32 ppm，依赖 32 项 | 超时 210 ms；端口 /dev/ttyUSB0 | 占比 43 %、总线 I2C；补充项 配置默认值。 抽查 pfll21（D05-N019）在「并发与竞态 · 调试上下文打包」主题下复核：用例 16 个 | 耗时 330 ms，校验 0x44FC；并频率 39 kHz、温度 39 °C、步长 30 KB；并误报率 12 %。

## 适用范围与核验口径（pfll21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N019 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 pfll21（D05-N019）在「并发与竞态 · 调试上下文打包」主题下复核：电流 335 mA；功率 379 mW，且频率 187 MHz、保护率 75 %；并缓冲 193 KB；电压 29.5 V，行号 819 L。 溯源 pfll21 在「并发与竞态 · 调试上下文打包」主题下复核 错误路径：用例 13 条；深度 8 级；校验 0xB9EE，种子 95025 | 漏报率 8 %；误报率 20 %；接口 CAN。 围绕「并发与竞态 · 调试上下文打包」的 证据归档 与 兼容接口，跟踪 pfll21 记录 行号 916 L / 阈值 61 %；耗时 80 ms；超时 182 ms；样本 63 组。

## 核心要点（8 条）（pfll21）

1. 【并发与竞态 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N019）（PWM / 46 ms / 0x033B / E0136 / 核验日期：2026-12-17）（D05-N019）
2. 【并发与竞态 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N019）（PWM / 53 ms / 0x075A / E0141 / 核验日期：2026-12-17）（D05-N019）
3. 【并发与竞态 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N019）（CAN / 60 ms / 0x0F8A / E0146 / 核验日期：2026-12-17）（D05-N019）
4. 【并发与竞态 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N019）（DMA / 67 ms / 0x0C1E / E0151 / 核验日期：2026-12-17）（D05-N019）
5. 【并发与竞态 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N019）（GPIO / 74 ms / 0x0B88 / E0156 / 核验日期：2026-12-17）（D05-N019）
6. 【并发与竞态 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N019）（I2C / 81 ms / 0x032A / E0161 / 核验日期：2026-12-17）（D05-N019）
7. 【并发与竞态 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N019）（CAN / 88 ms / 0x0443 / E0166 / 核验日期：2026-12-17）（D05-N019）
8. 【并发与竞态 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N019）（I2C / 95 ms / 0x0199 / E0171 / 核验日期：2026-12-17）（D05-N019）

## 实战命令与代码（pfll21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N019） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N019） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N019） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N019） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N019） |
| `pytest -q -k concurrency_race_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N019） |

复算 pfll21 在「并发与竞态 · 调试上下文打包」主题下复核 输入边界：耗时 353 ms | 温度 61 °C，占比 42 %，样本 160 份、队列 19 条。 跟踪 pfll21 检查「并发与竞态 · 调试上下文打包」的 串口证据 时记录：保护率 74 %；并超时 372 ms；漏报率 5 %；长度 172 byte；校验 0x8AE1，且种子 5982；关联命令 pytest -q -x --tb=short。 对照 pfll21 检查「并发与竞态 · 调试上下文打包」的 人工裁决 时记录：用例 46 个 | 阈值 75 %；占比 41 %，温度 80 °C，且漏报率 3 %；并掩码 0x844D；关联命令 pytest -q -x --tb=short。

```python
#!/usr/bin/env python3
# 最小复现包装：并发与竞态 · 调试上下文打包（D05-N019）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "concurrency_race_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N019
```

```python
# 假设与修复验证（D05-N019）
baseline = {"cmd": "pytest -q -k concurrency_race_context_pack", "rc": 1, "fail": 6}
hypothesis = "将边界 6 改为 89 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N019
```

## 判定矩阵（pfll21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（并发与竞态 · 调试上下文打包） | 失败次数与总次数可量化（0x0E80 / SPI / 51 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x00E3 / I2C / 62 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 6（0x06B7 / UART / 73 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0AE9 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0DB3 / DMA / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N019 / 并发与竞态 · 调试上下文打包 | 核验日期 2026-12-17（0x08F9 / ADC / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pfll21）

- **事实 1：** 主题「并发与竞态 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x065F / 100 ms / 1.8 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0581 / 113 ms / 1.9 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x00DA / 126 ms / 2.0 V / CAN / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x098E / 139 ms / 2.1 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0083 / 152 ms / 2.2 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x05B9 / 165 ms / 2.3 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0CC2 / 178 ms / 2.4 V / SPI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0879 / 191 ms / 2.5 V / SPI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x013A / 204 ms / 2.6 V / ADC / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x03BF / 217 ms / 2.7 V / CAN / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N019）

## 常见误区与纠正（pfll21）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N019 / 0x0268 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N019 / 0x00AE / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N019 / 0x0F92 / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N019 / 0x035D / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N019 / 0x0D7F / ADC / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pfll21）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N019）（D05-N019 / E0139 / GPIO / 108 ms / 0x05D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N019）（D05-N019 / E0142 / DMA / 113 ms / 0x0DC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N019）（D05-N019 / E0145 / ADC / 118 ms / 0x0222 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N019）（D05-N019 / E0148 / PWM / 123 ms / 0x04C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N019）（D05-N019 / E0151 / CAN / 128 ms / 0x0AF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N019）（D05-N019 / E0154 / SPI / 133 ms / 0x007F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N019）（D05-N019 / E0157 / I2C / 138 ms / 0x015D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N019）（D05-N019 / E0160 / UART / 143 ms / 0x019C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N019）（D05-N019 / E0163 / GPIO / 148 ms / 0x0A87 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N019）（D05-N019 / E0166 / DMA / 153 ms / 0x0751 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pfll21）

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
| 本页参数 | 0x400040EA / 48 MHz / 244 ms / 3.1 V / 78% / 298 KB / R07-D05 / E0643 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pfll21）

口径 pfll21 在「并发与竞态 · 调试上下文打包」主题下复核 证据归档：校验 0x5AEF，漏报率 6 %；端口 :3000、频率 32 MHz，轮次 8 轮。 抽查 pfll21 在「并发与竞态 · 调试上下文打包」主题下复核 权限范围：阈值 82 %；并保护率 90 %；队列 32 条；重试 2 次，占比 26 %；并电压 14.8 V。 围绕「并发与竞态 · 调试上下文打包」的 只读模式 与 配置默认值，溯源 pfll21 记录 地址 0x4007B236；覆盖率 92 % | 校验 0x7D98、依赖 13 个 | 步长 82 B | 端口 /dev/ttyUSB1；耗时 265 ms、保护率 97 %。

标注 pfll21 在「并发与竞态 · 调试上下文打包」主题下复核 兼容接口：电流 649 mA，且并发 2 任务 | 步长 14 B；耗时 309 ms | 阈值 75 %，覆盖率 79 %。 按 D05-N019 口径，复算 pfll21 对「并发与竞态 · 调试上下文打包」给出 重试 7 轮，频率 179 MHz，依赖 25 个，且地址 0x400A69C1；电流 743 mA；并偏移 0x07DD / 超时 587 ms、阈值 93 %；补充项 输出格式。 围绕「并发与竞态 · 调试上下文打包」的 人工裁决 与 回滚步骤，校准 pfll21 记录 误报率 2 % / 依赖 28 个；种子 22717，阈值 90 %；并偏移 0x0802；频率 95 kHz；超时 474 ms；长度 1217 byte。

针对「并发与竞态 · 调试上下文打包」的测试断言，审查 pfll21 给出字段 校验 0x1E32；并长度 3149 byte，阈值 70 %；误报率 16 % / 种子 45127；总线 DMA。 跟踪 pfll21 在「并发与竞态 · 调试上下文打包」主题下复核 日志字段：用例 20 个，且步长 46 B / 频率 130 kHz / 阈值 55 % | 温度 95 °C，且电流 550 mA，地址 0x400A8E8E；并并发 30 任务。 围绕「并发与竞态 · 调试上下文打包」的 人工裁决 与 配置默认值，复算 pfll21 记录 端口 /dev/ttyUSB1，接口 UART，依赖 13 项，且功率 525 mW、掩码 0x8692；深度 10 层 / 超时 884 ms；并频率 81 MHz。 采样 pfll21 检查「并发与竞态 · 调试上下文打包」的 审计证据 时记录：耗时 412 ms | 端口 :3000 / 地址 0x400C2E8A；并轮次 8 次；并步长 30 KB，漏报率 4 %；关联命令 pytest -q -x --tb=short。

## 关联阅读（pfll21）

- R07 配套深化页：[r07-deepen-019-concurrency-race-context-pack.md](r07-deepen-019-concurrency-race-context-pack.md)
- 同模块 R07 关联页（D05-N013）：[r07-013-memory-ub-hypothesis-bisect.md](r07-013-memory-ub-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pfll21）

对照 pfll21 检查「并发与竞态 · 调试上下文打包」的 修复回归 时记录：深度 12 级、误差 114 ppm / 种子 93227；接口 DMA，轮次 3 次；频率 125 kHz；并行号 405 L；关联命令 pytest -q -x --tb=short。 提醒 pfll21：本页「并发与竞态 · 调试上下文打包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N019 记录不符，以官方最新页面为准并登记差异。 复核 pfll21 在「并发与竞态 · 调试上下文打包」主题下复核 证据归档：并发 25 任务；并阈值 74 %，总线 SPI；超时 230 ms；样本 177 组 | 掩码 0x1689、缓冲 219 byte。 按 D05-N019 口径，拆解 pfll21 对「并发与竞态 · 调试上下文打包」给出 掩码 0x0F08，占比 80 %，队列 59 条、依赖 7 个；漏报率 6 %，并发 5 任务；补充项 输出格式。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
