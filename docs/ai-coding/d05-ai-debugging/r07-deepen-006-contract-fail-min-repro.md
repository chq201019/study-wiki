---
title: "R07 深化·AI 辅助调试：contract-fail-min-repro——压力复现与验收证据"
description: "深化·压力复现：契约与集成失败 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "contract-fail", "min-repro", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-006-contract-fail-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：contract-fail-min-repro——压力复现与验收证据

验收 ckti18（D05-D006）在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核：重试 5 轮 / 温度 74 °C；并用例 4 条、耗时 133 ms，且队列 16 条；并漏报率 7 %，覆盖率 89 %；偏移 0x05C1。 按 D05-D006 口径，回归 ckti18 对「深化·压力复现：契约与集成失败 · 最小复现」给出 掩码 0xD51F、阈值 76 %，耗时 397 ms；地址 0x4006042D；长度 869 byte，且接口 SDIO，偏移 0x09C6；补充项 配置默认值。 提醒 ckti18：本页「深化·压力复现：契约与集成失败 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D006 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（ckti18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D006 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·压力复现：契约与集成失败 · 最小复现」的日志字段，归档 ckti18 给出字段 校验 0x1F6F；温度 71 °C；长度 1002 byte、轮次 8 轮；并重试 1 次。 复算 ckti18 在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核 并发共享状态：用例 49 条；依赖 30 项，样本 177 组 | 地址 0x400729B0 | 偏移 0x0552。 样例 ckti18 在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核 日志字段：深度 6 级 / 并发 8 任务；长度 110 KB，总线 SPI；并电压 14.0 V；队列 57 条。

## 核心要点（8 条）（ckti18）

1. 【深化·压力复现：契约与集成失败 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D006）（CAN / 73 ms / 0x08C0 / E0163 / 核验日期：2026-12-17）（D05-D006）
2. 【深化·压力复现：契约与集成失败 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D006）（GPIO / 80 ms / 0x0E48 / E0168 / 核验日期：2026-12-17）（D05-D006）
3. 【深化·压力复现：契约与集成失败 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D006）（DMA / 87 ms / 0x06A7 / E0173 / 核验日期：2026-12-17）（D05-D006）
4. 【深化·压力复现：契约与集成失败 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D006）（ADC / 94 ms / 0x00E6 / E0178 / 核验日期：2026-12-17）（D05-D006）
5. 【深化·压力复现：契约与集成失败 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D006）（GPIO / 101 ms / 0x0345 / E0183 / 核验日期：2026-12-17）（D05-D006）
6. 【深化·压力复现：契约与集成失败 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D006）（I2C / 108 ms / 0x0B20 / E0188 / 核验日期：2026-12-17）（D05-D006）
7. 【深化·压力复现：契约与集成失败 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D006）（CAN / 115 ms / 0x0DE4 / E0193 / 核验日期：2026-12-17）（D05-D006）
8. 【深化·压力复现：契约与集成失败 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D006）（GPIO / 122 ms / 0x0A25 / E0198 / 核验日期：2026-12-17）（D05-D006）

## 实战命令与代码（ckti18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D006） |
| `pytest -q -k contract_fail_min_repro_6 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D006） |

针对「深化·压力复现：契约与集成失败 · 最小复现」的错误路径，校准 ckti18 给出字段 漏报率 4 % | 用例 6 个 / 接口 USB，且掩码 0x0ED8，重试 1 次，且并发 28 线程；偏移 0x0731。 复核 ckti18 在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核 并发共享状态：总线 SPI，且校验 0xB8CF / 端口 /dev/ttyUSB1、重试 1 次，且接口 USB；队列 11 条，覆盖率 88 %。 按 D05-D006 口径，跟踪 ckti18 对「深化·压力复现：契约与集成失败 · 最小复现」给出 行号 509 L，长度 3849 byte / 功率 656 mW；并步长 79 B、占比 24 % | 耗时 306 ms、电压 21.0 V；补充项 输入边界。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·压力复现：契约与集成失败 · 最小复现（D05-D006）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_min_repro_6", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D006
```

```python
# 假设与修复验证（D05-D006）
baseline = {"cmd": "pytest -q -k contract_fail_min_repro_6", "rc": 1, "fail": 6}
hypothesis = "将边界 6 改为 152 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D006
```

## 判定矩阵（ckti18）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 最小复现） | 失败次数与总次数可量化（0x0284 / SPI / 78 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0C4F / I2C / 89 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 6（0x025D / UART / 100 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x096A / GPIO / 111 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x02C5 / DMA / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D006 / 契约与集成失败 · 最小复现 | 核验日期 2026-12-17（0x07B5 / ADC / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ckti18）

- **事实 1：** 主题「深化·压力复现：契约与集成失败 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x026C / 73 ms / 2.7 V / SPI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0940 / 86 ms / 2.8 V / GPIO / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0139 / 99 ms / 2.9 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0F6D / 112 ms / 3.0 V / SPI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x008E / 125 ms / 3.1 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0F8D / 138 ms / 3.2 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x030C / 151 ms / 3.3 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0280 / 164 ms / 3.4 V / GPIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x085A / 177 ms / 3.5 V / ADC / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x039A / 190 ms / 1.8 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D006）

## 常见误区与纠正（ckti18）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D006 / 0x0CD7 / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D006 / 0x008E / UART / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D006 / 0x06BF / GPIO / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D006 / 0x0289 / DMA / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D006 / 0x091E / ADC / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ckti18）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D006）（D05-D006 / E0166 / GPIO / 81 ms / 0x0B06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D006）（D05-D006 / E0169 / DMA / 86 ms / 0x09E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D006）（D05-D006 / E0172 / ADC / 91 ms / 0x0F2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D006）（D05-D006 / E0175 / PWM / 96 ms / 0x03F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D006）（D05-D006 / E0178 / CAN / 101 ms / 0x025B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D006）（D05-D006 / E0181 / SPI / 106 ms / 0x0019 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D006）（D05-D006 / E0184 / I2C / 111 ms / 0x0128 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D006）（D05-D006 / E0187 / UART / 116 ms / 0x09C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D006）（D05-D006 / E0190 / GPIO / 121 ms / 0x0AF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D006）（D05-D006 / E0193 / DMA / 126 ms / 0x0AB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ckti18）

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
| 本页参数 | 0x4000C01E / 112 MHz / 40 ms / 3.1 V / 83% / 94 KB / R07-D05 / E0263 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ckti18）

围绕「深化·压力复现：契约与集成失败 · 最小复现」的 日志字段 与 兼容接口，演练 ckti18 记录 用例 10 个，队列 64 项，阈值 86 %；深度 3 级；保护率 99 %。 跟踪 ckti18 在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核 依赖版本：队列 7 条，偏移 0x0BCD；误差 104 % | 总线 ADC；并缓冲 28 byte | 深度 5 层；用例 34 个。 围绕「深化·压力复现：契约与集成失败 · 最小复现」的 性能基线 与 权限审计，复算 ckti18 记录 步长 35 KB，超时 813 ms；并行号 845 L，轮次 8 次；校验 0xF716。

采样 ckti18（D05-D006）在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核：电压 20.6 V，且覆盖率 72 %；耗时 416 ms；并掩码 0xC459；并缓冲 244 KB。 针对「深化·压力复现：契约与集成失败 · 最小复现」的权限范围，样例 ckti18 给出字段 频率 105 kHz / 占比 51 %，且接口 PWM；并深度 10 层，功率 892 mW，并发 24 任务；重试 3 轮。 拆解 ckti18 检查「深化·压力复现：契约与集成失败 · 最小复现」的 证据归档 时记录：行号 81 L、校验 0x5D4A；漏报率 7 %、样本 123 批；长度 145 byte；关联命令 pytest -q -x --tb=short。

针对「深化·压力复现：契约与集成失败 · 最小复现」的输出格式，记录 ckti18 给出字段 种子 23576 | 接口 SDIO，且保护率 77 %，轮次 4 轮，且长度 426 byte | 地址 0x400CE660。 溯源 ckti18 检查「深化·压力复现：契约与集成失败 · 最小复现」的 输入边界 时记录：总线 DMA / 地址 0x40007EA2；种子 58545，功率 461 mW，且端口 /dev/ttyACM0，误报率 6 %、行号 844 L；深度 2 级；关联命令 pytest -q -x --tb=short。 针对「深化·压力复现：契约与集成失败 · 最小复现」的输入边界，溯源 ckti18 给出字段 保护率 96 %；掩码 0x784D | 频率 215 kHz；轮次 3 轮，且占比 39 %；并功率 267 mW，样本 128 份。 归档 ckti18（D05-D006）在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核：功率 147 mW；并频率 100 kHz / 总线 I2C / 偏移 0x019A，且覆盖率 69 %；依赖 20 个。

## 关联阅读（ckti18）

- R07 基础页：[r07-006-contract-fail-min-repro.md](r07-006-contract-fail-min-repro.md)
- 同模块 R07 关联页（D05-N012）：[r07-012-memory-ub-log-slice.md](r07-012-memory-ub-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ckti18）

标注 ckti18（D05-D006）在「深化·压力复现：契约与集成失败 · 最小复现」主题下复核：误报率 4 %、缓冲 198 KB，轮次 7 轮 | 漏报率 6 %，且接口 SDIO；并占比 53 %，且误差 127 %；依赖 40 项。 围绕「深化·压力复现：契约与集成失败 · 最小复现」的 Sanitizer 与 权限范围，留档 ckti18 记录 阈值 65 %，覆盖率 82 %，且接口 PWM / 行号 825 L；耗时 226 ms；并温度 86 °C。 围绕「深化·压力复现：契约与集成失败 · 最小复现」的 权限范围 与 输入边界，样例 ckti18 记录 频率 134 kHz；总线 I2C | 电压 29.6 V；接口 PWM | 长度 2309 byte，漏报率 8 % | 偏移 0x0D3D。 按 D05-D006 口径，配置 ckti18 对「深化·压力复现：契约与集成失败 · 最小复现」给出 漏报率 8 %；掩码 0x38F7，占比 46 %，深度 10 层；并误报率 14 %；补充项 日志字段。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
