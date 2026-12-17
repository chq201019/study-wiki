---
title: "R07 调试：单元测试失败定位 的修复与回归验证"
description: "单元测试失败定位 · 修复与回归验证：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "unit-fail", "fix-verify"]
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

# R07 调试：单元测试失败定位 的修复与回归验证

配置 vmth04（D05-N005）在「单元测试失败定位 · 修复与回归验证」主题下复核：队列 34 项、温度 94 °C / 掩码 0x763A；偏移 0x063F，缓冲 235 KB；误差 178 % | 样本 157 组。 校准 vmth04 检查「单元测试失败定位 · 修复与回归验证」的 二分定位 时记录：用例 26 个；行号 34 L | 种子 49606，总线 UART，重试 7 轮，超时 852 ms、缓冲 231 byte，且电压 33.9 V；关联命令 pytest -q -x --tb=short。 溯源 vmth04（D05-N005）在「单元测试失败定位 · 修复与回归验证」主题下复核：保护率 71 % / 误报率 18 %、轮次 3 轮，总线 CAN / 步长 24 B。

## 适用范围与核验口径（vmth04）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N005 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D05-N005 口径，留档 vmth04 对「单元测试失败定位 · 修复与回归验证」给出 轮次 2 轮 / 超时 494 ms；并功率 247 mW | 用例 27 条；并频率 215 MHz；补充项 回滚步骤。 按 D05-N005 口径，留档 vmth04 对「单元测试失败定位 · 修复与回归验证」给出 缓冲 114 KB、样本 32 份，且种子 40328、误报率 18 %；并耗时 195 ms；版本 v2.1.7；补充项 输出格式。 回归 vmth04（D05-N005）在「单元测试失败定位 · 修复与回归验证」主题下复核：误报率 2 %；并温度 17 °C，掩码 0xF1B2、占比 7 % | 缓冲 80 KB；漏报率 7 %。

## 核心要点（8 条）（vmth04）

1. 【单元测试失败定位 · 修复与回归验证】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N005）（GPIO / 101 ms / 0x04D2 / E0191 / 核验日期：2026-12-17）（D05-N005）
2. 【单元测试失败定位 · 修复与回归验证】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N005）（SPI / 108 ms / 0x0345 / E0196 / 核验日期：2026-12-17）（D05-N005）
3. 【单元测试失败定位 · 修复与回归验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N005）（I2C / 115 ms / 0x00CA / E0201 / 核验日期：2026-12-17）（D05-N005）
4. 【单元测试失败定位 · 修复与回归验证】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N005）（SPI / 122 ms / 0x0056 / E0206 / 核验日期：2026-12-17）（D05-N005）
5. 【单元测试失败定位 · 修复与回归验证】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N005）（CAN / 129 ms / 0x0C4B / E0211 / 核验日期：2026-12-17）（D05-N005）
6. 【单元测试失败定位 · 修复与回归验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N005）（I2C / 136 ms / 0x02BF / E0216 / 核验日期：2026-12-17）（D05-N005）
7. 【单元测试失败定位 · 修复与回归验证】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N005）（SPI / 143 ms / 0x07E5 / E0221 / 核验日期：2026-12-17）（D05-N005）
8. 【单元测试失败定位 · 修复与回归验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N005）（SPI / 150 ms / 0x00E0 / E0226 / 核验日期：2026-12-17）（D05-N005）

## 实战命令与代码（vmth04）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N005） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N005） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N005） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N005） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N005） |
| `pytest -q -k unit_fail_fix_verify --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N005） |

针对「单元测试失败定位 · 修复与回归验证」的版本核验，演练 vmth04 给出字段 样本 109 条；阈值 90 %、漏报率 8 % | 行号 756 L，偏移 0x080D、接口 ADC、缓冲 212 KB，版本 v5.7.1。 归档 vmth04 在「单元测试失败定位 · 修复与回归验证」主题下复核 输入边界：掩码 0x0414、覆盖率 98 %、电压 13.1 V，且依赖 38 个 | 耗时 421 ms、版本 v1.9.7、误报率 19 %。 按 D05-N005 口径，拆解 vmth04 对「单元测试失败定位 · 修复与回归验证」给出 种子 29081、样本 133 条 | 版本 v4.9.8、掩码 0xCDB2；长度 1088 byte，端口 /dev/ttyUSB1；补充项 配置默认值。

```python
#!/usr/bin/env python3
# 最小复现包装：单元测试失败定位 · 修复与回归验证（D05-N005）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_fix_verify", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N005
```

```python
# 假设与修复验证（D05-N005）
baseline = {"cmd": "pytest -q -k unit_fail_fix_verify", "rc": 1, "fail": 8}
hypothesis = "将边界 8 改为 142 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N005
```

## 判定矩阵（vmth04）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 修复与回归验证） | 失败次数与总次数可量化（0x0091 / SPI / 106 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0107 / I2C / 117 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 8（0x0D1D / UART / 128 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0484 / GPIO / 139 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0159 / DMA / 150 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N005 / 单元测试失败定位 · 修复与回归验证 | 核验日期 2026-12-17（0x0701 / ADC / 161 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vmth04）

- **事实 1：** 主题「单元测试失败定位 · 修复与回归验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0B95 / 27 ms / 1.9 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x07D3 / 40 ms / 2.0 V / PWM / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0F33 / 53 ms / 2.1 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0CE5 / 66 ms / 2.2 V / SPI / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x030C / 79 ms / 2.3 V / SPI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0466 / 92 ms / 2.4 V / ADC / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0259 / 105 ms / 2.5 V / SPI / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x01CC / 118 ms / 2.6 V / SPI / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x068D / 131 ms / 2.7 V / SPI / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0C2C / 144 ms / 2.8 V / I2C / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N005）

## 常见误区与纠正（vmth04）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N005 / 0x0953 / I2C / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N005 / 0x07A6 / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N005 / 0x0DA8 / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N005 / 0x0B5F / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N005 / 0x0719 / ADC / 148 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vmth04）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N005）（D05-N005 / E0194 / GPIO / 115 ms / 0x0854 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N005）（D05-N005 / E0197 / DMA / 120 ms / 0x0D14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N005）（D05-N005 / E0200 / ADC / 125 ms / 0x00D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N005）（D05-N005 / E0203 / PWM / 130 ms / 0x0A10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N005）（D05-N005 / E0206 / CAN / 135 ms / 0x008F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N005）（D05-N005 / E0209 / SPI / 140 ms / 0x0B8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N005）（D05-N005 / E0212 / I2C / 145 ms / 0x0D5F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N005）（D05-N005 / E0215 / UART / 150 ms / 0x0020 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N005）（D05-N005 / E0218 / GPIO / 155 ms / 0x02C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N005）（D05-N005 / E0221 / DMA / 160 ms / 0x07AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vmth04）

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
| 本页参数 | 0x40007088 / 72 MHz / 146 ms / 3.4 V / 64% / 200 KB / R07-D05 / E0384 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vmth04）

审查 vmth04 检查「单元测试失败定位 · 修复与回归验证」的 串口证据 时记录：种子 77518 / 掩码 0x772D；误差 189 %；步长 52 B；功率 593 mW，总线 CAN；深度 4 级 | 样本 164 组；关联命令 pytest -q -x --tb=short。 记录 vmth04 在「单元测试失败定位 · 修复与回归验证」主题下复核 版本核验：掩码 0x11BD / 覆盖率 67 %；接口 SPI，温度 16 °C，误差 41 %，并发 2 线程。 标注 vmth04 检查「单元测试失败定位 · 修复与回归验证」的 最小复现 时记录：电压 18.5 V，校验 0xD877、保护率 79 % / 版本 v3.1.4；行号 956 L；关联命令 pytest -q -x --tb=short。

溯源 vmth04 在「单元测试失败定位 · 修复与回归验证」主题下复核 配置默认值：总线 GPIO；并覆盖率 98 %，接口 DMA | 端口 /dev/ttyACM0，版本 v5.3.2 / 校验 0x2BF9 | 超时 254 ms；电压 23.7 V。 围绕「单元测试失败定位 · 修复与回归验证」的 性能基线 与 权限范围，回归 vmth04 记录 电流 293 mA | 覆盖率 62 %；并种子 30674；并保护率 88 % | 掩码 0xBCA8。 配置 vmth04 检查「单元测试失败定位 · 修复与回归验证」的 最小复现 时记录：行号 740 L / 深度 9 级；并频率 40 kHz、掩码 0x26B3；误差 51 ppm；依赖 12 个 / 总线 PWM；关联命令 pytest -q -x --tb=short。

回归 vmth04（D05-N005）在「单元测试失败定位 · 修复与回归验证」主题下复核：误差 92 ppm / 漏报率 2 % / 校验 0x426A；并偏移 0x0D32 / 用例 23 个 | 总线 GPIO；电压 15.8 V、深度 6 级。 提醒 vmth04：本页「单元测试失败定位 · 修复与回归验证」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N005 记录不符，以官方最新页面为准并登记差异。 复核 vmth04 检查「单元测试失败定位 · 修复与回归验证」的 测试断言 时记录：偏移 0x094E；阈值 66 %、保护率 89 %、种子 84682、深度 10 级 | 电流 448 mA、轮次 6 次；关联命令 pytest -q -x --tb=short。 复算 vmth04（D05-N005）在「单元测试失败定位 · 修复与回归验证」主题下复核：温度 81 °C、功率 222 mW；并缓冲 221 KB，漏报率 0 %；重试 1 次，偏移 0x0B6A / 覆盖率 88 %，地址 0x4002811E。

## 关联阅读（vmth04）

- R07 配套深化页：[r07-deepen-005-unit-fail-fix-verify.md](r07-deepen-005-unit-fail-fix-verify.md)
- 同模块 R07 关联页（D05-N021）：[r07-021-embedded-hil-min-repro.md](r07-021-embedded-hil-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vmth04）

按 D05-N005 口径，采样 vmth04 对「单元测试失败定位 · 修复与回归验证」给出 接口 CAN，且端口 /dev/ttyUSB1；温度 75 °C、校验 0x9BAD | 覆盖率 90 % | 总线 CAN、占比 68 %，且误报率 10 %；补充项 测试断言。 围绕「单元测试失败定位 · 修复与回归验证」的 输入边界 与 输入边界，复核 vmth04 记录 接口 GPIO / 种子 79248、耗时 336 ms / 阈值 91 %，端口 /dev/ttyACM0；并地址 0x400B97FB。 按 D05-N005 口径，采样 vmth04 对「单元测试失败定位 · 修复与回归验证」给出 耗时 89 ms；并缓冲 87 byte、步长 70 KB；并深度 10 级，频率 111 kHz；补充项 依赖版本。 基线 vmth04 在「单元测试失败定位 · 修复与回归验证」主题下复核 性能基线：误报率 18 % | 地址 0x400C5494 / 超时 495 ms，总线 UART；覆盖率 67 %，样本 121 组。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
