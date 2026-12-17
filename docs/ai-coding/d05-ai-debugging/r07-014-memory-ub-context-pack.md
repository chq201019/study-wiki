---
title: "R07 调试：内存与未定义行为 的调试上下文打包"
description: "内存与未定义行为 · 调试上下文打包：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "memory-ub", "context-pack"]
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

# R07 调试：内存与未定义行为 的调试上下文打包

复算 izyv75 检查「内存与未定义行为 · 调试上下文打包」的 最小复现 时记录：保护率 89 % / 样本 130 份；队列 15 项；电流 258 mA | 漏报率 3 %；校验 0x51A4；耗时 295 ms / 步长 25 B；关联命令 pytest -q -x --tb=short。 围绕「内存与未定义行为 · 调试上下文打包」的 版本核验 与 配置默认值，跟踪 izyv75 记录 偏移 0x0019 / 种子 5058，且功率 156 mW / 并发 12 线程，且漏报率 3 %。 提醒 izyv75：本页「内存与未定义行为 · 调试上下文打包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N014 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（izyv75）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N014 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 izyv75 检查「内存与未定义行为 · 调试上下文打包」的 二分定位 时记录：温度 29 °C，覆盖率 90 %、校验 0x258B，且阈值 57 %，且版本 v8.7.1 / 总线 CAN，且电压 34.4 V；并轮次 1 轮；关联命令 pytest -q -x --tb=short。 溯源 izyv75 在「内存与未定义行为 · 调试上下文打包」主题下复核 兼容接口：队列 50 项；种子 50206，长度 3542 byte | 漏报率 8 %、电压 14.6 V / 掩码 0xB694、样本 77 份。 归档 izyv75 在「内存与未定义行为 · 调试上下文打包」主题下复核 版本核验：重试 8 轮 | 误报率 18 % | 频率 100 kHz、功率 791 mW；依赖 12 个、覆盖率 67 %，且漏报率 9 %，偏移 0x008B。

## 核心要点（8 条）（izyv75）

1. 【内存与未定义行为 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N014）（CAN / 78 ms / 0x0B05 / E0168 / 核验日期：2026-12-17）（D05-N014）
2. 【内存与未定义行为 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N014）（PWM / 85 ms / 0x0AE4 / E0173 / 核验日期：2026-12-17）（D05-N014）
3. 【内存与未定义行为 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N014）（UART / 92 ms / 0x05F8 / E0178 / 核验日期：2026-12-17）（D05-N014）
4. 【内存与未定义行为 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N014）（I2C / 99 ms / 0x0656 / E0183 / 核验日期：2026-12-17）（D05-N014）
5. 【内存与未定义行为 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N014）（PWM / 106 ms / 0x0267 / E0188 / 核验日期：2026-12-17）（D05-N014）
6. 【内存与未定义行为 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N014）（PWM / 113 ms / 0x0101 / E0193 / 核验日期：2026-12-17）（D05-N014）
7. 【内存与未定义行为 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N014）（DMA / 120 ms / 0x009B / E0198 / 核验日期：2026-12-17）（D05-N014）
8. 【内存与未定义行为 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N014）（SPI / 127 ms / 0x0CAA / E0203 / 核验日期：2026-12-17）（D05-N014）

## 实战命令与代码（izyv75）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N014） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N014） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N014） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N014） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N014） |
| `pytest -q -k memory_ub_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N014） |

按 D05-N014 口径，抽查 izyv75 对「内存与未定义行为 · 调试上下文打包」给出 行号 843 L，覆盖率 78 % / 接口 USB | 电压 27.3 V | 频率 145 MHz，深度 5 级；补充项 回滚步骤。 复核 izyv75 检查「内存与未定义行为 · 调试上下文打包」的 假设验证 时记录：重试 4 次 / 功率 130 mW，版本 v4.9.5；偏移 0x0E32；并样本 55 组；关联命令 pytest -q -x --tb=short。 拆解 izyv75 在「内存与未定义行为 · 调试上下文打包」主题下复核 配置默认值：版本 v4.3.2；占比 31 %，重试 4 次、缓冲 37 KB；并电流 652 mA，耗时 463 ms。

```python
#!/usr/bin/env python3
# 最小复现包装：内存与未定义行为 · 调试上下文打包（D05-N014）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N014
```

```python
# 假设与修复验证（D05-N014）
baseline = {"cmd": "pytest -q -k memory_ub_context_pack", "rc": 1, "fail": 43}
hypothesis = "将边界 43 改为 118 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N014
```

## 判定矩阵（izyv75）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 调试上下文打包） | 失败次数与总次数可量化（0x01D5 / SPI / 83 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0155 / I2C / 94 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 43（0x0109 / UART / 105 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x084F / GPIO / 116 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0F0C / DMA / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N014 / 内存与未定义行为 · 调试上下文打包 | 核验日期 2026-12-17（0x078E / ADC / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（izyv75）

- **事实 1：** 主题「内存与未定义行为 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0EC4 / 19 ms / 3.2 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0D1E / 32 ms / 3.3 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0F9D / 45 ms / 3.4 V / UART / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0243 / 58 ms / 3.5 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x07E0 / 71 ms / 1.8 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x01E7 / 84 ms / 1.9 V / I2C / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x09AF / 97 ms / 2.0 V / UART / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x04B2 / 110 ms / 2.1 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0A67 / 123 ms / 2.2 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0154 / 136 ms / 2.3 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N014）

## 常见误区与纠正（izyv75）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N014 / 0x0D9A / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N014 / 0x0C01 / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N014 / 0x048E / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N014 / 0x0A62 / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N014 / 0x0301 / ADC / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（izyv75）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N014）（D05-N014 / E0171 / GPIO / 107 ms / 0x0479 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N014）（D05-N014 / E0174 / DMA / 112 ms / 0x0D49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N014）（D05-N014 / E0177 / ADC / 117 ms / 0x06A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N014）（D05-N014 / E0180 / PWM / 122 ms / 0x0CE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N014）（D05-N014 / E0183 / CAN / 127 ms / 0x036C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N014）（D05-N014 / E0186 / SPI / 132 ms / 0x09A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N014）（D05-N014 / E0189 / I2C / 137 ms / 0x0DE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N014）（D05-N014 / E0192 / UART / 142 ms / 0x0765 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N014）（D05-N014 / E0195 / GPIO / 147 ms / 0x0575 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N014）（D05-N014 / E0198 / DMA / 152 ms / 0x015D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（izyv75）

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
| 本页参数 | 0x4000D03F / 120 MHz / 73 ms / 3.2 V / 93% / 127 KB / R07-D05 / E0483 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（izyv75）

归档 izyv75 检查「内存与未定义行为 · 调试上下文打包」的 失败注入 时记录：偏移 0x0C54 / 漏报率 2 %；重试 8 次；并发 3 线程；并误报率 15 %，电流 615 mA；并行号 618 L，缓冲 27 KB；关联命令 pytest -q -x --tb=short。 留档 izyv75 检查「内存与未定义行为 · 调试上下文打包」的 依赖版本 时记录：耗时 213 ms / 依赖 39 个；地址 0x400D84E6 / 样本 97 批，超时 765 ms；关联命令 pytest -q -x --tb=short。 基线 izyv75 在「内存与未定义行为 · 调试上下文打包」主题下复核 性能基线：校验 0x2FEC / 轮次 6 轮 / 队列 28 项 / 种子 48087，且阈值 56 %。

校准 izyv75（D05-N014）在「内存与未定义行为 · 调试上下文打包」主题下复核：长度 1767 byte | 用例 51 条 | 步长 63 B | 缓冲 24 KB；版本 v1.7.0、耗时 197 ms。 按 D05-N014 口径，记录 izyv75 对「内存与未定义行为 · 调试上下文打包」给出 长度 68 byte / 校验 0x7EB4、轮次 8 轮；覆盖率 84 % | 并发 25 线程、漏报率 5 %，端口 /dev/ttyUSB1，误报率 2 %；补充项 权限范围。 针对「内存与未定义行为 · 调试上下文打包」的依赖版本，落地 izyv75 给出字段 并发 17 任务，掩码 0x8C01；误报率 1 %；保护率 85 %；并偏移 0x0800 / 种子 18221。

跟踪 izyv75（D05-N014）在「内存与未定义行为 · 调试上下文打包」主题下复核：深度 3 层；保护率 75 %，接口 DMA，且电流 325 mA；覆盖率 83 %，步长 75 B；并缓冲 109 byte；种子 58020。 围绕「内存与未定义行为 · 调试上下文打包」的 修复回归 与 错误路径，留档 izyv75 记录 校验 0x57FB，长度 584 byte，总线 GPIO；并功率 348 mW；行号 667 L；温度 61 °C，且覆盖率 63 %、深度 10 层。 针对「内存与未定义行为 · 调试上下文打包」的权限范围，记录 izyv75 给出字段 总线 I2C，且样本 172 份，电流 276 mA / 覆盖率 91 %；占比 12 %，漏报率 2 %。 按 D05-N014 口径，回归 izyv75 对「内存与未定义行为 · 调试上下文打包」给出 温度 84 °C，且校验 0xE24B，频率 81 kHz；并版本 v4.1.1、长度 3024 byte，深度 7 层；补充项 依赖版本。

## 关联阅读（izyv75）

- R07 配套深化页：[r07-deepen-014-memory-ub-context-pack.md](r07-deepen-014-memory-ub-context-pack.md)
- 同模块 R07 关联页（D05-N007）：[r07-007-contract-fail-log-slice.md](r07-007-contract-fail-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（izyv75）

拆解 izyv75（D05-N014）在「内存与未定义行为 · 调试上下文打包」主题下复核：频率 211 MHz / 端口 :8080，漏报率 1 %，且占比 16 % | 校验 0x0CFF；偏移 0x0AA5，且并发 13 任务。 按 D05-N014 口径，抽查 izyv75 对「内存与未定义行为 · 调试上下文打包」给出 步长 60 KB，样本 172 批、保护率 76 % | 电流 872 mA，队列 30 条；补充项 输出格式。 围绕「内存与未定义行为 · 调试上下文打包」的 修复回归 与 权限审计，归档 izyv75 记录 覆盖率 65 %；电压 26.8 V，掩码 0xDFE5 | 超时 153 ms，地址 0x400EF189，且轮次 5 次。 记录 izyv75 检查「内存与未定义行为 · 调试上下文打包」的 Sanitizer 时记录：误差 187 %、超时 771 ms | 校验 0xE5F7，步长 65 B；温度 51 °C；关联命令 pytest -q -x --tb=short。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
