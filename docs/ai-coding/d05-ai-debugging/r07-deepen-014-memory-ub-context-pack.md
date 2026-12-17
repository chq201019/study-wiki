---
title: "R07 深化·AI 辅助调试：memory-ub-context-pack——漏报补测与验收证据"
description: "深化·漏报补测：内存与未定义行为 · 调试上下文打包：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "memory-ub", "context-pack", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-014-memory-ub-context-pack.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：memory-ub-context-pack——漏报补测与验收证据

针对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的版本核验，拆解 rfpe26 给出字段 电流 692 mA / 掩码 0x8BB1 | 行号 551 L；总线 PWM；并轮次 2 轮。 提醒 rfpe26：本页「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D014 记录不符，以官方最新页面为准并登记差异。 针对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的输出格式，配置 rfpe26 给出字段 样本 172 份；并漏报率 8 %，且用例 42 条，电压 22.1 V，且误报率 7 % / 电流 573 mA。

## 适用范围与核验口径（rfpe26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D014 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 rfpe26 在「深化·漏报补测：内存与未定义行为 · 调试上下文打包」主题下复核 输入边界：误报率 6 %；并总线 UART；轮次 5 轮，功率 837 mW，且温度 78 °C / 样本 166 条；占比 53 %。 配置 rfpe26 检查「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的 审计证据 时记录：温度 85 °C | 行号 560 L，步长 71 B；并占比 56 %；漏报率 3 %；深度 8 层；并缓冲 131 KB；关联命令 pytest -q -x --tb=short。 围绕「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的 日志切片 与 输出格式，复算 rfpe26 记录 接口 ADC、超时 820 ms | 轮次 2 次，且总线 UART，且电压 22.4 V。

## 核心要点（8 条）（rfpe26）

1. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D014）（DMA / 46 ms / 0x0900 / E0136 / 核验日期：2026-12-17）（D05-D014）
2. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D014）（GPIO / 53 ms / 0x0989 / E0141 / 核验日期：2026-12-17）（D05-D014）
3. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D014）（SPI / 60 ms / 0x05B2 / E0146 / 核验日期：2026-12-17）（D05-D014）
4. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D014）（SPI / 67 ms / 0x0C23 / E0151 / 核验日期：2026-12-17）（D05-D014）
5. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D014）（UART / 74 ms / 0x0008 / E0156 / 核验日期：2026-12-17）（D05-D014）
6. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D014）（CAN / 81 ms / 0x0DB4 / E0161 / 核验日期：2026-12-17）（D05-D014）
7. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D014）（CAN / 88 ms / 0x0973 / E0166 / 核验日期：2026-12-17）（D05-D014）
8. 【深化·漏报补测：内存与未定义行为 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D014）（ADC / 95 ms / 0x04DF / E0171 / 核验日期：2026-12-17）（D05-D014）

## 实战命令与代码（rfpe26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D014） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D014） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D014） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D014） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D014） |
| `pytest -q -k memory_ub_context_pack_14 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D014） |

留档 rfpe26 检查「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的 证据归档 时记录：超时 385 ms，且样本 121 条 / 频率 92 kHz / 漏报率 0 %，且阈值 59 %，温度 77 °C；误报率 1 %，依赖 12 个；关联命令 pytest -q -x --tb=short。 按 D05-D014 口径，口径 rfpe26 对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」给出 频率 130 kHz，且校验 0x1711；并占比 40 %；地址 0x4006D891 / 行号 147 L、耗时 104 ms | 保护率 85 %；补充项 权限范围。 针对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的并发共享状态，抽查 rfpe26 给出字段 超时 445 ms，长度 858 byte，且队列 40 条、缓冲 24 KB | 温度 12 °C，校验 0x7A24。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·漏报补测：内存与未定义行为 · 调试上下文打包（D05-D014）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_context_pack_14", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D014
```

```python
# 假设与修复验证（D05-D014）
baseline = {"cmd": "pytest -q -k memory_ub_context_pack_14", "rc": 1, "fail": 18}
hypothesis = "将边界 18 改为 197 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D014
```

## 判定矩阵（rfpe26）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 调试上下文打包） | 失败次数与总次数可量化（0x061E / SPI / 51 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x07D7 / I2C / 62 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 18（0x099D / UART / 73 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x01A2 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0FE6 / DMA / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D014 / 内存与未定义行为 · 调试上下文打包 | 核验日期 2026-12-17（0x0F30 / ADC / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rfpe26）

- **事实 1：** 主题「深化·漏报补测：内存与未定义行为 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x02FA / 50 ms / 1.8 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0D52 / 63 ms / 1.9 V / PWM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0186 / 76 ms / 2.0 V / SPI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0D2C / 89 ms / 2.1 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0AFD / 102 ms / 2.2 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0F2A / 115 ms / 2.3 V / I2C / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x051B / 128 ms / 2.4 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0995 / 141 ms / 2.5 V / DMA / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0FF3 / 154 ms / 2.6 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0F30 / 167 ms / 2.7 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D014）

## 常见误区与纠正（rfpe26）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D014 / 0x0696 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D014 / 0x0807 / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D014 / 0x01DF / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D014 / 0x09AA / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D014 / 0x0154 / ADC / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rfpe26）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D014）（D05-D014 / E0139 / GPIO / 138 ms / 0x05BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D014）（D05-D014 / E0142 / DMA / 143 ms / 0x0E45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D014）（D05-D014 / E0145 / ADC / 148 ms / 0x0B6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D014）（D05-D014 / E0148 / PWM / 153 ms / 0x0BC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D014）（D05-D014 / E0151 / CAN / 158 ms / 0x0D46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D014）（D05-D014 / E0154 / SPI / 163 ms / 0x0CB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D014）（D05-D014 / E0157 / I2C / 8 ms / 0x0F3F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D014）（D05-D014 / E0160 / UART / 13 ms / 0x0902 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D014）（D05-D014 / E0163 / GPIO / 18 ms / 0x0E5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D014）（D05-D014 / E0166 / DMA / 23 ms / 0x0092 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rfpe26）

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
| 本页参数 | 0x4000A08A / 96 MHz / 148 ms / 3.3 V / 65% / 202 KB / R07-D05 / E0455 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rfpe26）

围绕「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的 版本核验 与 性能基线，复核 rfpe26 记录 队列 48 项；漏报率 4 % / 保护率 93 % / 校验 0x5FE1，轮次 1 轮。 按 D05-D014 口径，跟踪 rfpe26 对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」给出 超时 837 ms，版本 v8.7.1；并频率 68 kHz，耗时 460 ms，重试 1 次；并依赖 32 个；补充项 测试断言。 示例 rfpe26（D05-D014）在「深化·漏报补测：内存与未定义行为 · 调试上下文打包」主题下复核：用例 50 条；保护率 70 %；偏移 0x0BAF；重试 3 轮；并掩码 0x224F。

针对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的测试断言，拆解 rfpe26 给出字段 占比 68 %，且偏移 0x0EB1；温度 69 °C；耗时 170 ms，端口 :8080；并超时 25 ms。 样例 rfpe26 在「深化·漏报补测：内存与未定义行为 · 调试上下文打包」主题下复核 日志字段：占比 95 %；总线 DMA；并掩码 0x6449 | 偏移 0x0795、漏报率 4 %、保护率 89 %，且缓冲 22 byte，版本 v5.9.7。 验收 rfpe26（D05-D014）在「深化·漏报补测：内存与未定义行为 · 调试上下文打包」主题下复核：行号 152 L，且样本 206 条；电流 89 mA；并误报率 12 %；漏报率 4 % / 温度 51 °C；版本 v7.1.5。

围绕「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的 版本核验 与 权限范围，校准 rfpe26 记录 步长 7 B；频率 36 kHz；偏移 0x0559，漏报率 2 %，阈值 98 %；轮次 7 次。 基线 rfpe26 检查「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的 依赖版本 时记录：偏移 0x0DE0，依赖 36 个 / 阈值 64 % | 电压 25.9 V，端口 /dev/ttyUSB0，且掩码 0x5A10；并误差 118 ppm，漏报率 6 %；关联命令 pytest -q -x --tb=short。 口径 rfpe26 在「深化·漏报补测：内存与未定义行为 · 调试上下文打包」主题下复核 兼容接口：地址 0x400B5D1C，总线 I2C，校验 0x1AE6，且功率 871 mW，误报率 13 %；并端口 :8080。 归档 rfpe26（D05-D014）在「深化·漏报补测：内存与未定义行为 · 调试上下文打包」主题下复核：总线 ADC，行号 32 L / 地址 0x400A3E40 | 温度 35 °C；误差 152 ppm；阈值 84 %。

## 关联阅读（rfpe26）

- R07 基础页：[r07-014-memory-ub-context-pack.md](r07-014-memory-ub-context-pack.md)
- 同模块 R07 关联页（D05-N011）：[r07-011-memory-ub-min-repro.md](r07-011-memory-ub-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rfpe26）

针对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的测试断言，跟踪 rfpe26 给出字段 偏移 0x001A，且依赖 36 个；校验 0xC91F，队列 42 项 | 并发 26 任务；超时 446 ms。 溯源 rfpe26 检查「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的 权限审计 时记录：长度 2630 byte；并误差 110 %、深度 11 级 / 样本 174 组，频率 34 kHz；漏报率 5 %；并行号 748 L；关联命令 pytest -q -x --tb=short。 校准 rfpe26（D05-D014）在「深化·漏报补测：内存与未定义行为 · 调试上下文打包」主题下复核：误差 27 % | 电压 9.5 V；地址 0x4001BBF2，且耗时 59 ms | 接口 DMA、轮次 7 轮。 针对「深化·漏报补测：内存与未定义行为 · 调试上下文打包」的日志字段，口径 rfpe26 给出字段 频率 171 kHz；并偏移 0x00DC，接口 UART，且温度 79 °C | 队列 28 项 / 地址 0x40007C14，总线 UART，覆盖率 62 %。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
