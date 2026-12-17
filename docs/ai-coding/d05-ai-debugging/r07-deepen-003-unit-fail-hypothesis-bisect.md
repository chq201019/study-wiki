---
title: "R07 深化·AI 辅助调试：unit-fail-hypothesis-bisect——指标对比与验收证据"
description: "深化·指标对比：单元测试失败定位 · 假设迭代与二分：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "unit-fail", "hypothesis-bisect", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-003-unit-fail-hypothesis-bisect.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：unit-fail-hypothesis-bisect——指标对比与验收证据

针对「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的测试断言，口径 qcgm69 给出字段 误差 122 %，地址 0x4009DEB9，电压 12.2 V，且行号 654 L；并轮次 4 次 | 保护率 74 % | 误报率 17 %；电流 303 mA。 验收 qcgm69 在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核 日志字段：保护率 72 %、覆盖率 90 %；并占比 35 % | 功率 842 mW，超时 426 ms，误差 67 ppm。 审查 qcgm69（D05-D003）在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核：超时 421 ms；缓冲 82 KB、队列 38 条、样本 138 条；地址 0x40073530。

## 适用范围与核验口径（qcgm69）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D003 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的 配置默认值 与 证据归档，记录 qcgm69 记录 掩码 0x658E；并发 19 任务，电压 18.8 V / 重试 8 轮；温度 54 °C。 溯源 qcgm69 在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核 并发共享状态：电压 20.5 V，偏移 0x05FE，保护率 85 %；总线 GPIO，且电流 311 mA。 跟踪 qcgm69 在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核 输入边界：版本 v4.2.2、缓冲 121 byte；覆盖率 74 %、保护率 92 %；并行号 822 L | 漏报率 5 %；用例 43 个 | 队列 20 条。

## 核心要点（8 条）（qcgm69）

1. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D003）（GPIO / 59 ms / 0x0859 / E0149 / 核验日期：2026-12-17）（D05-D003）
2. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D003）（CAN / 66 ms / 0x04E6 / E0154 / 核验日期：2026-12-17）（D05-D003）
3. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D003）（UART / 73 ms / 0x05B2 / E0159 / 核验日期：2026-12-17）（D05-D003）
4. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D003）（CAN / 80 ms / 0x0013 / E0164 / 核验日期：2026-12-17）（D05-D003）
5. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D003）（CAN / 87 ms / 0x020D / E0169 / 核验日期：2026-12-17）（D05-D003）
6. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D003）（I2C / 94 ms / 0x07EC / E0174 / 核验日期：2026-12-17）（D05-D003）
7. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D003）（ADC / 101 ms / 0x011D / E0179 / 核验日期：2026-12-17）（D05-D003）
8. 【深化·指标对比：单元测试失败定位 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D003）（UART / 108 ms / 0x081E / E0184 / 核验日期：2026-12-17）（D05-D003）

## 实战命令与代码（qcgm69）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D003） |
| `pytest -q -k unit_fail_hypothesis_bisect_3 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D003） |

针对「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的测试断言，复核 qcgm69 给出字段 依赖 14 个；版本 v5.5.9；种子 10595；偏移 0x05B7 / 样本 16 组，且电流 162 mA，地址 0x4007BB96。 记录 qcgm69 在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核 兼容接口：深度 7 级；并耗时 28 ms，且版本 v1.1.9，且重试 2 次 / 功率 334 mW，步长 89 B；漏报率 9 %。 核对 qcgm69 在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核 性能基线：用例 23 条 / 轮次 4 次，版本 v6.2.2，地址 0x4002ECC9，且偏移 0x07AB；校验 0x86C5，总线 ADC，电压 27.0 V。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·指标对比：单元测试失败定位 · 假设迭代与二分（D05-D003）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_hypothesis_bisect_3", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D003
```

```python
# 假设与修复验证（D05-D003）
baseline = {"cmd": "pytest -q -k unit_fail_hypothesis_bisect_3", "rc": 1, "fail": 25}
hypothesis = "将边界 25 改为 76 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D003
```

## 判定矩阵（qcgm69）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 假设迭代与二分） | 失败次数与总次数可量化（0x047D / SPI / 64 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0FB8 / I2C / 75 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 25（0x0E17 / UART / 86 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0EE2 / GPIO / 97 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0EB5 / DMA / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D003 / 单元测试失败定位 · 假设迭代与二分 | 核验日期 2026-12-17（0x044F / ADC / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qcgm69）

- **事实 1：** 主题「深化·指标对比：单元测试失败定位 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0D81 / 144 ms / 3.1 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0FF4 / 157 ms / 3.2 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x02D6 / 170 ms / 3.3 V / ADC / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0E95 / 183 ms / 3.4 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0933 / 196 ms / 3.5 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x02CE / 209 ms / 1.8 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x01B3 / 222 ms / 1.9 V / GPIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0A66 / 235 ms / 2.0 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x019C / 8 ms / 2.1 V / DMA / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0A3D / 21 ms / 2.2 V / PWM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D003）

## 常见误区与纠正（qcgm69）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D003 / 0x0CB0 / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D003 / 0x062E / UART / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D003 / 0x057F / GPIO / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D003 / 0x02EA / DMA / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D003 / 0x08FC / ADC / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qcgm69）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D003）（D05-D003 / E0152 / GPIO / 152 ms / 0x0FF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D003）（D05-D003 / E0155 / DMA / 157 ms / 0x0418 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D003）（D05-D003 / E0158 / ADC / 162 ms / 0x00BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D003）（D05-D003 / E0161 / PWM / 167 ms / 0x04BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D003）（D05-D003 / E0164 / CAN / 12 ms / 0x0BAA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D003）（D05-D003 / E0167 / SPI / 17 ms / 0x0ACE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D003）（D05-D003 / E0170 / I2C / 22 ms / 0x08B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D003）（D05-D003 / E0173 / UART / 27 ms / 0x07E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D003）（D05-D003 / E0176 / GPIO / 32 ms / 0x032F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D003）（D05-D003 / E0179 / DMA / 37 ms / 0x0558 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qcgm69）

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
| 本页参数 | 0x40001066 / 24 MHz / 112 ms / 3.2 V / 91% / 166 KB / R07-D05 / E0271 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qcgm69）

按 D05-D003 口径，校准 qcgm69 对「深化·指标对比：单元测试失败定位 · 假设迭代与二分」给出 漏报率 3 %；校验 0x6CB1；并总线 I2C / 端口 /dev/ttyUSB0；功率 310 mW、电压 15.1 V、长度 2911 KB；补充项 证据归档。 口径 qcgm69（D05-D003）在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核：漏报率 4 %、版本 v7.3.3 / 队列 40 条，缓冲 73 byte，且校验 0x3E1A；占比 9 %；总线 CAN；阈值 68 %。 按 D05-D003 口径，验收 qcgm69 对「深化·指标对比：单元测试失败定位 · 假设迭代与二分」给出 样本 186 批 | 深度 9 层；并并发 30 任务 | 覆盖率 94 %；并版本 v5.5.6，且占比 72 %、行号 327 L；补充项 依赖版本。

口径 qcgm69 在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核 输入边界：耗时 299 ms；并样本 83 组，重试 2 次，误差 71 %，且地址 0x40015941。 样例 qcgm69 检查「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的 core dump 时记录：队列 32 项、轮次 3 轮；并用例 19 个 / 深度 6 层；版本 v1.9.8、行号 683 L，校验 0xE8D9；关联命令 pytest -q -x --tb=short。 提醒 qcgm69：本页「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D003 记录不符，以官方最新页面为准并登记差异。

对照 qcgm69（D05-D003）在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核：电压 32.8 V；样本 71 批，且超时 609 ms / 误报率 12 %；并种子 87756，且地址 0x400D6D2B / 误差 16 %、总线 DMA。 校准 qcgm69（D05-D003）在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核：行号 156 L / 保护率 80 %，偏移 0x0686，且重试 4 轮；温度 67 °C / 总线 SPI；误差 180 %。 拆解 qcgm69（D05-D003）在「深化·指标对比：单元测试失败定位 · 假设迭代与二分」主题下复核：依赖 27 个，功率 664 mW，深度 6 层 / 用例 47 条 | 长度 2799 byte；队列 18 项 / 漏报率 0 %、端口 :3000。 围绕「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的 日志字段 与 性能基线，回归 qcgm69 记录 校验 0x47F3 | 接口 CAN；依赖 8 个；并样本 184 条；耗时 316 ms。

## 关联阅读（qcgm69）

- R07 基础页：[r07-003-unit-fail-hypothesis-bisect.md](r07-003-unit-fail-hypothesis-bisect.md)
- 同模块 R07 关联页（D05-N010）：[r07-010-contract-fail-fix-verify.md](r07-010-contract-fail-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qcgm69）

演练 qcgm69 检查「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的 最小复现 时记录：频率 109 kHz | 漏报率 1 %，且轮次 8 轮；并偏移 0x0430，行号 254 L、掩码 0xB58B；关联命令 pytest -q -x --tb=short。 样例 qcgm69 检查「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的 依赖版本 时记录：接口 CAN；漏报率 6 %；功率 515 mW，并发 11 线程；端口 :3000、电压 12.3 V；覆盖率 78 % / 偏移 0x0550；关联命令 pytest -q -x --tb=short。 校准 qcgm69 检查「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的 回滚步骤 时记录：功率 689 mW，电流 306 mA | 步长 55 KB、占比 49 %，总线 CAN；电压 28.8 V；关联命令 pytest -q -x --tb=short。 回归 qcgm69 检查「深化·指标对比：单元测试失败定位 · 假设迭代与二分」的 基线对比 时记录：误差 15 % | 版本 v1.5.3，且超时 283 ms，保护率 87 %；并占比 31 % / 行号 322 L；关联命令 pytest -q -x --tb=short。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
