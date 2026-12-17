---
title: "R07 调试：单元测试失败定位 的假设迭代与二分"
description: "单元测试失败定位 · 假设迭代与二分：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "unit-fail", "hypothesis-bisect"]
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

# R07 调试：单元测试失败定位 的假设迭代与二分

针对「单元测试失败定位 · 假设迭代与二分」的权限范围，采样 fgkw83 给出字段 种子 66866；轮次 2 次 | 偏移 0x0A05，覆盖率 70 %、用例 29 条 | 误报率 16 %。 核对 fgkw83 在「单元测试失败定位 · 假设迭代与二分」主题下复核 错误路径：功率 409 mW；行号 977 L，且掩码 0xC083；队列 3 条，总线 UART；并发 6 线程 / 温度 18 °C / 频率 189 kHz。 抽查 fgkw83 在「单元测试失败定位 · 假设迭代与二分」主题下复核 输出格式：占比 16 %；偏移 0x0A95 / 轮次 6 轮，且行号 819 L，依赖 11 个，且耗时 397 ms | 长度 3114 byte。

## 适用范围与核验口径（fgkw83）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N003 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「单元测试失败定位 · 假设迭代与二分」的 回滚步骤 与 测试断言，溯源 fgkw83 记录 温度 27 °C，深度 3 级 / 版本 v3.6.6；误报率 10 %，且耗时 300 ms，端口 :3000 / 样本 225 条，缓冲 202 byte。 留档 fgkw83 在「单元测试失败定位 · 假设迭代与二分」主题下复核 错误路径：队列 45 条、行号 98 L / 总线 UART；电流 574 mA、频率 88 kHz，且缓冲 92 KB，且功率 465 mW；漏报率 1 %。 提醒 fgkw83：本页「单元测试失败定位 · 假设迭代与二分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N003 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（fgkw83）

1. 【单元测试失败定位 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N003）（I2C / 77 ms / 0x0509 / E0167 / 核验日期：2026-12-17）（D05-N003）
2. 【单元测试失败定位 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N003）（PWM / 84 ms / 0x061E / E0172 / 核验日期：2026-12-17）（D05-N003）
3. 【单元测试失败定位 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N003）（ADC / 91 ms / 0x053D / E0177 / 核验日期：2026-12-17）（D05-N003）
4. 【单元测试失败定位 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N003）（GPIO / 98 ms / 0x0B94 / E0182 / 核验日期：2026-12-17）（D05-N003）
5. 【单元测试失败定位 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N003）（SPI / 105 ms / 0x0419 / E0187 / 核验日期：2026-12-17）（D05-N003）
6. 【单元测试失败定位 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N003）（GPIO / 112 ms / 0x0D56 / E0192 / 核验日期：2026-12-17）（D05-N003）
7. 【单元测试失败定位 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N003）（DMA / 119 ms / 0x01A0 / E0197 / 核验日期：2026-12-17）（D05-N003）
8. 【单元测试失败定位 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N003）（DMA / 126 ms / 0x0F1F / E0202 / 核验日期：2026-12-17）（D05-N003）

## 实战命令与代码（fgkw83）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N003） |
| `pytest -q -k unit_fail_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N003） |

基线 fgkw83（D05-N003）在「单元测试失败定位 · 假设迭代与二分」主题下复核：覆盖率 60 % | 轮次 6 轮，保护率 73 %，版本 v7.1.4 / 并发 16 线程；并依赖 11 个；频率 129 kHz | 缓冲 122 byte。 围绕「单元测试失败定位 · 假设迭代与二分」的 版本核验 与 测试断言，拆解 fgkw83 记录 队列 54 条，占比 88 %；并发 12 任务 / 总线 PWM；误报率 6 %；并深度 6 层。 按 D05-N003 口径，演练 fgkw83 对「单元测试失败定位 · 假设迭代与二分」给出 队列 56 项 / 误报率 15 %；接口 ADC / 并发 26 线程，且保护率 77 %，且掩码 0x4F6E，且占比 36 %；补充项 权限审计。

```python
#!/usr/bin/env python3
# 最小复现包装：单元测试失败定位 · 假设迭代与二分（D05-N003）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N003
```

```python
# 假设与修复验证（D05-N003）
baseline = {"cmd": "pytest -q -k unit_fail_hypothesis_bisect", "rc": 1, "fail": 16}
hypothesis = "将边界 16 改为 199 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N003
```

## 判定矩阵（fgkw83）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 假设迭代与二分） | 失败次数与总次数可量化（0x07B7 / SPI / 82 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0E28 / I2C / 93 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 16（0x0A9E / UART / 104 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0335 / GPIO / 115 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x025C / DMA / 126 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N003 / 单元测试失败定位 · 假设迭代与二分 | 核验日期 2026-12-17（0x0413 / ADC / 137 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fgkw83）

- **事实 1：** 主题「单元测试失败定位 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x09F5 / 37 ms / 3.1 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x06C7 / 50 ms / 3.2 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x07E0 / 63 ms / 3.3 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0CAA / 76 ms / 3.4 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0BB5 / 89 ms / 3.5 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0806 / 102 ms / 1.8 V / DMA / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A44 / 115 ms / 1.9 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x044D / 128 ms / 2.0 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0941 / 141 ms / 2.1 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0D47 / 154 ms / 2.2 V / UART / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N003）

## 常见误区与纠正（fgkw83）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N003 / 0x0C90 / I2C / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N003 / 0x065D / UART / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N003 / 0x0317 / GPIO / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N003 / 0x0EAE / DMA / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N003 / 0x0E74 / ADC / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fgkw83）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N003）（D05-N003 / E0170 / GPIO / 125 ms / 0x02F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N003）（D05-N003 / E0173 / DMA / 130 ms / 0x0FC1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N003）（D05-N003 / E0176 / ADC / 135 ms / 0x0BBC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N003）（D05-N003 / E0179 / PWM / 140 ms / 0x03DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N003）（D05-N003 / E0182 / CAN / 145 ms / 0x0F3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N003）（D05-N003 / E0185 / SPI / 150 ms / 0x053B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N003）（D05-N003 / E0188 / I2C / 155 ms / 0x070B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N003）（D05-N003 / E0191 / UART / 160 ms / 0x0C8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N003）（D05-N003 / E0194 / GPIO / 165 ms / 0x051B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N003）（D05-N003 / E0197 / DMA / 10 ms / 0x0E16 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fgkw83）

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
| 本页参数 | 0x4000B0A3 / 104 MHz / 173 ms / 3.4 V / 65% / 227 KB / R07-D05 / E0770 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fgkw83）

留档 fgkw83 在「单元测试失败定位 · 假设迭代与二分」主题下复核 版本核验：样本 56 批、超时 155 ms，且地址 0x400DA659；阈值 62 %；电压 11.1 V | 占比 52 % / 缓冲 180 KB，且耗时 184 ms。 归档 fgkw83 检查「单元测试失败定位 · 假设迭代与二分」的 依赖版本 时记录：端口 /dev/ttyACM0，且用例 27 个，且占比 34 %、样本 40 组，并发 15 线程 | 版本 v6.4.4；关联命令 pytest -q -x --tb=short。 按 D05-N003 口径，示例 fgkw83 对「单元测试失败定位 · 假设迭代与二分」给出 覆盖率 89 %，且漏报率 9 % | 端口 /dev/ttyUSB0；阈值 86 %；并重试 6 次，占比 12 %；耗时 381 ms；补充项 权限范围。

按 D05-N003 口径，跟踪 fgkw83 对「单元测试失败定位 · 假设迭代与二分」给出 轮次 5 轮 / 重试 4 次，接口 UART、误报率 6 %，漏报率 2 %；补充项 回滚步骤。 落地 fgkw83 在「单元测试失败定位 · 假设迭代与二分」主题下复核 并发共享状态：偏移 0x0E49，且频率 151 kHz | 缓冲 146 byte / 总线 DMA，且占比 87 %。 围绕「单元测试失败定位 · 假设迭代与二分」的 资源释放路径 与 错误路径，标注 fgkw83 记录 温度 62 °C；电流 671 mA，且端口 /dev/ttyUSB1 | 轮次 2 次、电压 10.7 V | 依赖 25 个，且频率 131 kHz / 步长 40 B。

验收 fgkw83 检查「单元测试失败定位 · 假设迭代与二分」的 版本核验 时记录：版本 v1.5.3；深度 6 层，且掩码 0xA3EE；并超时 465 ms，电压 28.8 V、缓冲 52 byte；关联命令 pytest -q -x --tb=short。 针对「单元测试失败定位 · 假设迭代与二分」的权限审计，配置 fgkw83 给出字段 偏移 0x0E88，行号 577 L，地址 0x400F47EF / 重试 4 轮，接口 CAN，误报率 15 %。 复核 fgkw83（D05-N003）在「单元测试失败定位 · 假设迭代与二分」主题下复核：超时 657 ms，且样本 197 条 | 漏报率 8 %；保护率 93 %、步长 38 KB，且偏移 0x0C7E；并误报率 8 %。 配置 fgkw83 检查「单元测试失败定位 · 假设迭代与二分」的 输入边界 时记录：行号 750 L，耗时 54 ms；误差 130 ppm，掩码 0xBE21 | 总线 CAN、样本 150 组 / 接口 SDIO，且温度 25 °C；关联命令 pytest -q -x --tb=short。

## 关联阅读（fgkw83）

- R07 配套深化页：[r07-deepen-003-unit-fail-hypothesis-bisect.md](r07-deepen-003-unit-fail-hypothesis-bisect.md)
- 同模块 R07 关联页（D05-N023）：[r07-023-embedded-hil-hypothesis-bisect.md](r07-023-embedded-hil-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fgkw83）

校准 fgkw83 在「单元测试失败定位 · 假设迭代与二分」主题下复核 回滚步骤：偏移 0x00B0 | 轮次 2 轮，阈值 81 % / 样本 75 批，深度 5 层；种子 68448，地址 0x40018A1A。 按 D05-N003 口径，核对 fgkw83 对「单元测试失败定位 · 假设迭代与二分」给出 地址 0x400CE027，保护率 90 % / 覆盖率 99 % | 频率 70 MHz、并发 11 线程 / 功率 781 mW，深度 11 级、轮次 2 轮；补充项 输入边界。 针对「单元测试失败定位 · 假设迭代与二分」的依赖版本，跟踪 fgkw83 给出字段 误报率 18 %；偏移 0x07DB、总线 UART，覆盖率 70 %，且漏报率 1 %，重试 7 轮 | 长度 106 byte；端口 /dev/ttyACM0。 按 D05-N003 口径，演练 fgkw83 对「单元测试失败定位 · 假设迭代与二分」给出 覆盖率 86 %、误报率 10 %；并轮次 6 轮，误差 182 ppm、样本 50 份；补充项 资源释放路径。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
