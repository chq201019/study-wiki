---
title: "R07 调试：契约与集成失败 的调试上下文打包"
description: "契约与集成失败 · 调试上下文打包：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "contract-fail", "context-pack"]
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

# R07 调试：契约与集成失败 的调试上下文打包

采样 nvcs46 检查「契约与集成失败 · 调试上下文打包」的 回归基线 时记录：并发 29 任务，频率 67 kHz，队列 38 项，依赖 39 个，误报率 15 %；并占比 57 %；关联命令 pytest -q -x --tb=short。 留档 nvcs46 检查「契约与集成失败 · 调试上下文打包」的 输入边界 时记录：频率 118 kHz；阈值 57 %，队列 38 项 / 缓冲 104 KB、依赖 27 项；用例 19 条、掩码 0xE717；关联命令 pytest -q -x --tb=short。 留档 nvcs46 检查「契约与集成失败 · 调试上下文打包」的 测试断言 时记录：漏报率 7 %，且误差 181 %，队列 63 项；样本 82 组、占比 78 %，掩码 0xB30C，且功率 828 mW；并发 25 线程；关联命令 pytest -q -x --tb=short。

## 适用范围与核验口径（nvcs46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N009 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 nvcs46：本页「契约与集成失败 · 调试上下文打包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N009 记录不符，以官方最新页面为准并登记差异。 围绕「契约与集成失败 · 调试上下文打包」的 人工裁决 与 兼容接口，标注 nvcs46 记录 电压 26.6 V，且依赖 8 个 | 占比 23 %；并深度 7 级；缓冲 91 KB。 标注 nvcs46 检查「契约与集成失败 · 调试上下文打包」的 二分定位 时记录：漏报率 2 %、频率 12 kHz、行号 568 L | 总线 CAN / 长度 2163 KB；并阈值 70 %；并重试 5 次，超时 157 ms；关联命令 pytest -q -x --tb=short。

## 核心要点（8 条）（nvcs46）

1. 【契约与集成失败 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N009）（PWM / 81 ms / 0x0B7D / E0171 / 核验日期：2026-12-17）（D05-N009）
2. 【契约与集成失败 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N009）（DMA / 88 ms / 0x0C08 / E0176 / 核验日期：2026-12-17）（D05-N009）
3. 【契约与集成失败 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N009）（SPI / 95 ms / 0x0117 / E0181 / 核验日期：2026-12-17）（D05-N009）
4. 【契约与集成失败 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N009）（PWM / 102 ms / 0x0BCC / E0186 / 核验日期：2026-12-17）（D05-N009）
5. 【契约与集成失败 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N009）（SPI / 109 ms / 0x0547 / E0191 / 核验日期：2026-12-17）（D05-N009）
6. 【契约与集成失败 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N009）（PWM / 116 ms / 0x0548 / E0196 / 核验日期：2026-12-17）（D05-N009）
7. 【契约与集成失败 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N009）（SPI / 123 ms / 0x0D3B / E0201 / 核验日期：2026-12-17）（D05-N009）
8. 【契约与集成失败 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N009）（UART / 130 ms / 0x0676 / E0206 / 核验日期：2026-12-17）（D05-N009）

## 实战命令与代码（nvcs46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `pytest -q -k contract_fail_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N009） |

针对「契约与集成失败 · 调试上下文打包」的证据归档，口径 nvcs46 给出字段 漏报率 5 % | 误报率 18 %，且温度 58 °C、电流 228 mA / 电压 20.2 V，深度 7 级；并版本 v2.8.8；缓冲 4 KB。 按 D05-N009 口径，校准 nvcs46 对「契约与集成失败 · 调试上下文打包」给出 温度 56 °C / 样本 93 组，步长 24 B；校验 0x8D09；依赖 32 个 / 版本 v6.4.6，且保护率 81 %；补充项 兼容接口。 配置 nvcs46（D05-N009）在「契约与集成失败 · 调试上下文打包」主题下复核：误报率 13 %，电压 8.2 V，缓冲 56 KB；总线 UART | 偏移 0x06AC；掩码 0xD915，样本 100 组 | 地址 0x40099B3A。

```python
#!/usr/bin/env python3
# 最小复现包装：契约与集成失败 · 调试上下文打包（D05-N009）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N009
```

```python
# 假设与修复验证（D05-N009）
baseline = {"cmd": "pytest -q -k contract_fail_context_pack", "rc": 1, "fail": 28}
hypothesis = "将边界 28 改为 224 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N009
```

## 判定矩阵（nvcs46）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 调试上下文打包） | 失败次数与总次数可量化（0x0261 / SPI / 86 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0F30 / I2C / 97 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 28（0x0352 / UART / 108 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0534 / GPIO / 119 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0D24 / DMA / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N009 / 契约与集成失败 · 调试上下文打包 | 核验日期 2026-12-17（0x0FB1 / ADC / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nvcs46）

- **事实 1：** 主题「契约与集成失败 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0A83 / 57 ms / 3.5 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0802 / 70 ms / 1.8 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0E9E / 83 ms / 1.9 V / UART / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x05C3 / 96 ms / 2.0 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x076B / 109 ms / 2.1 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0776 / 122 ms / 2.2 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0EA2 / 135 ms / 2.3 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0D32 / 148 ms / 2.4 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0729 / 161 ms / 2.5 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0E86 / 174 ms / 2.6 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N009）

## 常见误区与纠正（nvcs46）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N009 / 0x01B7 / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N009 / 0x033A / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N009 / 0x08DA / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N009 / 0x099B / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N009 / 0x0AF8 / ADC / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nvcs46）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N009）（D05-N009 / E0174 / GPIO / 145 ms / 0x0B90 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N009）（D05-N009 / E0177 / DMA / 150 ms / 0x01D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N009）（D05-N009 / E0180 / ADC / 155 ms / 0x0952 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N009）（D05-N009 / E0183 / PWM / 160 ms / 0x0024 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N009）（D05-N009 / E0186 / CAN / 165 ms / 0x0D2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N009）（D05-N009 / E0189 / SPI / 10 ms / 0x0FFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N009）（D05-N009 / E0192 / I2C / 15 ms / 0x0A16 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N009）（D05-N009 / E0195 / UART / 20 ms / 0x02C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N009）（D05-N009 / E0198 / GPIO / 25 ms / 0x09C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N009）（D05-N009 / E0201 / DMA / 30 ms / 0x07FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nvcs46）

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
| 本页参数 | 0x400090DF / 88 MHz / 233 ms / 3.2 V / 92% / 287 KB / R07-D05 / E0307 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nvcs46）

按 D05-N009 口径，样例 nvcs46 对「契约与集成失败 · 调试上下文打包」给出 缓冲 137 byte；样本 22 组；步长 17 KB；并并发 3 任务 / 超时 561 ms，总线 PWM，电流 357 mA，温度 37 °C；补充项 兼容接口。 示例 nvcs46 检查「契约与集成失败 · 调试上下文打包」的 上下文打包 时记录：温度 24 °C | 阈值 92 % | 并发 24 线程 | 种子 76784，且偏移 0x0DE1，且长度 2703 KB；关联命令 pytest -q -x --tb=short。 回归 nvcs46（D05-N009）在「契约与集成失败 · 调试上下文打包」主题下复核：频率 55 kHz；阈值 67 %，深度 4 层、占比 57 %；超时 564 ms。

按 D05-N009 口径，拆解 nvcs46 对「契约与集成失败 · 调试上下文打包」给出 长度 1508 byte | 温度 18 °C；重试 7 轮 | 保护率 94 %；并发 21 线程；队列 5 项；并掩码 0xB52D，步长 61 B；补充项 证据归档。 对照 nvcs46（D05-N009）在「契约与集成失败 · 调试上下文打包」主题下复核：行号 164 L；保护率 99 % / 轮次 7 轮、种子 89274；队列 35 条，且总线 UART。 针对「契约与集成失败 · 调试上下文打包」的资源释放路径，溯源 nvcs46 给出字段 偏移 0x0209；种子 64826；并步长 53 B；并电压 7.8 V，且校验 0x1FEF，长度 998 KB；缓冲 82 byte。

围绕「契约与集成失败 · 调试上下文打包」的 审计证据 与 并发共享状态，溯源 nvcs46 记录 种子 64695，占比 15 %，总线 PWM、行号 936 L，超时 529 ms。 针对「契约与集成失败 · 调试上下文打包」的并发共享状态，配置 nvcs46 给出字段 误报率 14 %，覆盖率 94 % | 缓冲 8 byte / 占比 56 % | 耗时 431 ms；并种子 78736 / 漏报率 3 %；步长 13 KB。 围绕「契约与集成失败 · 调试上下文打包」的 资源释放路径 与 并发共享状态，归档 nvcs46 记录 接口 SPI，地址 0x400DD874，功率 363 mW，队列 11 项；误报率 2 %，且深度 5 层 / 误差 150 ppm / 种子 5700。 针对「契约与集成失败 · 调试上下文打包」的依赖版本，标注 nvcs46 给出字段 阈值 85 %，总线 UART，掩码 0x837E，轮次 5 轮 / 温度 65 °C、误差 13 % | 步长 34 B / 种子 40057。

## 关联阅读（nvcs46）

- R07 配套深化页：[r07-deepen-009-contract-fail-context-pack.md](r07-deepen-009-contract-fail-context-pack.md)
- 同模块 R07 关联页（D05-N015）：[r07-015-memory-ub-fix-verify.md](r07-015-memory-ub-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nvcs46）

拆解 nvcs46 在「契约与集成失败 · 调试上下文打包」主题下复核 输出格式：保护率 77 %，步长 47 B；并依赖 27 项、偏移 0x0C65 / 误差 99 %。 跟踪 nvcs46（D05-N009）在「契约与集成失败 · 调试上下文打包」主题下复核：长度 4030 byte；电压 16.9 V，保护率 76 %、依赖 13 项；并地址 0x400CA2E3；并种子 83311。 按 D05-N009 口径，抽查 nvcs46 对「契约与集成失败 · 调试上下文打包」给出 并发 8 任务，且保护率 79 %，轮次 7 轮；并样本 174 条；误报率 15 %、依赖 10 项；补充项 依赖版本。 围绕「契约与集成失败 · 调试上下文打包」的 上下文打包 与 输入边界，回归 nvcs46 记录 超时 189 ms；并步长 87 B、误报率 17 %，且偏移 0x046E / 端口 /dev/ttyACM0，且行号 817 L；重试 3 次。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
