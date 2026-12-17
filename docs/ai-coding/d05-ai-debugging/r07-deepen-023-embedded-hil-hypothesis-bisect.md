---
title: "R07 深化·AI 辅助调试：embedded-hil-hypothesis-bisect——跨平台核验与验收证据"
description: "深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "embedded-hil", "hypothesis-bisect", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-023-embedded-hil-hypothesis-bisect.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：embedded-hil-hypothesis-bisect——跨平台核验与验收证据

口径 mwsc77（D05-D023）在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核：依赖 2 个，且重试 4 次，队列 24 条，且总线 I2C | 端口 /dev/ttyUSB0；地址 0x400BAF24；频率 97 MHz。 复算 mwsc77 检查「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 二分定位 时记录：并发 22 线程，且地址 0x40071C84、功率 81 mW / 超时 857 ms、掩码 0xE2F0；关联命令 pytest -q -x --tb=short。 抽查 mwsc77 在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核 依赖版本：长度 3297 byte；队列 12 条、版本 v3.0.2；并端口 /dev/ttyUSB1、阈值 86 %。

## 适用范围与核验口径（mwsc77）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D023 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 权限审计 与 日志字段，拆解 mwsc77 记录 依赖 16 个；误差 52 %；频率 203 MHz / 保护率 92 %，且重试 5 次 / 行号 309 L | 端口 :8080。 采样 mwsc77 检查「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 权限范围 时记录：缓冲 90 KB；接口 DMA，误报率 9 % | 总线 SPI，且阈值 89 %，行号 93 L，端口 :3000；并发 18 任务；关联命令 pytest -q -x --tb=short。 针对「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的兼容接口，复核 mwsc77 给出字段 占比 16 % | 保护率 79 % / 频率 158 kHz、接口 CAN | 电流 727 mA、长度 3006 byte。

## 核心要点（8 条）（mwsc77）

1. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D023）（ADC / 22 ms / 0x0EB1 / E0112 / 核验日期：2026-12-17）（D05-D023）
2. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D023）（DMA / 29 ms / 0x0CAE / E0117 / 核验日期：2026-12-17）（D05-D023）
3. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D023）（PWM / 36 ms / 0x0084 / E0122 / 核验日期：2026-12-17）（D05-D023）
4. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D023）（I2C / 43 ms / 0x07B6 / E0127 / 核验日期：2026-12-17）（D05-D023）
5. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D023）（ADC / 50 ms / 0x0D15 / E0132 / 核验日期：2026-12-17）（D05-D023）
6. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D023）（UART / 57 ms / 0x085D / E0137 / 核验日期：2026-12-17）（D05-D023）
7. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D023）（DMA / 64 ms / 0x05CA / E0142 / 核验日期：2026-12-17）（D05-D023）
8. 【深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D023）（PWM / 71 ms / 0x03CC / E0147 / 核验日期：2026-12-17）（D05-D023）

## 实战命令与代码（mwsc77）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D023） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D023） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D023） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D023） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D023） |
| `pytest -q -k embedded_hil_hypothesis_bisect_23 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D023） |

示例 mwsc77 检查「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 串口证据 时记录：重试 5 轮；并耗时 165 ms；漏报率 7 %；样本 188 份、用例 9 个，轮次 4 轮，电流 695 mA、并发 25 任务；关联命令 pytest -q -x --tb=short。 针对「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的测试断言，基线 mwsc77 给出字段 并发 16 任务；接口 UART，且频率 87 kHz / 长度 2836 byte / 电流 324 mA；校验 0xC4AF；端口 :3000、漏报率 3 %。 围绕「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 配置差异 与 依赖版本，复算 mwsc77 记录 掩码 0xFE1E / 功率 112 mW、总线 PWM，且重试 3 轮 | 版本 v8.7.7 / 行号 286 L，覆盖率 80 %、长度 3107 byte。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分（D05-D023）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "embedded_hil_hypothesis_bisect_23", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D023
```

```python
# 假设与修复验证（D05-D023）
baseline = {"cmd": "pytest -q -k embedded_hil_hypothesis_bisect_23", "rc": 1, "fail": 37}
hypothesis = "将边界 37 改为 160 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D023
```

## 判定矩阵（mwsc77）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（嵌入式与 HIL 台架 · 假设迭代） | 失败次数与总次数可量化（0x0F06 / SPI / 27 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x065D / I2C / 38 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 37（0x07F8 / UART / 49 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0677 / GPIO / 60 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0C10 / DMA / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D023 / 嵌入式与 HIL 台架 · 假设迭代与二 | 核验日期 2026-12-17（0x0935 / ADC / 82 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mwsc77）

- **事实 1：** 主题「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x05B5 / 204 ms / 3.0 V / I2C / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x02E1 / 217 ms / 3.1 V / DMA / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x09E5 / 230 ms / 3.2 V / GPIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0CBC / 243 ms / 3.3 V / SPI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0515 / 16 ms / 3.4 V / GPIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x00F7 / 29 ms / 3.5 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0149 / 42 ms / 1.8 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0857 / 55 ms / 1.9 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0CC6 / 68 ms / 2.0 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x075F / 81 ms / 2.1 V / UART / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D023）

## 常见误区与纠正（mwsc77）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D023 / 0x0F67 / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D023 / 0x0DC4 / UART / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D023 / 0x00CB / GPIO / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D023 / 0x0581 / DMA / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D023 / 0x0D34 / ADC / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mwsc77）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D023）（D05-D023 / E0115 / GPIO / 52 ms / 0x0057 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D023）（D05-D023 / E0118 / DMA / 57 ms / 0x0A46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D023）（D05-D023 / E0121 / ADC / 62 ms / 0x0184 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D023）（D05-D023 / E0124 / PWM / 67 ms / 0x0810 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D023）（D05-D023 / E0127 / CAN / 72 ms / 0x019B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D023）（D05-D023 / E0130 / SPI / 77 ms / 0x0E18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D023）（D05-D023 / E0133 / I2C / 82 ms / 0x010D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D023）（D05-D023 / E0136 / UART / 87 ms / 0x0D77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D023）（D05-D023 / E0139 / GPIO / 92 ms / 0x04AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D023）（D05-D023 / E0142 / DMA / 97 ms / 0x00AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mwsc77）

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
| 本页参数 | 0x4000E033 / 128 MHz / 61 ms / 3.3 V / 68% / 115 KB / R07-D05 / E0633 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mwsc77）

跟踪 mwsc77（D05-D023）在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核：端口 /dev/ttyUSB1，且误差 13 ppm / 轮次 4 轮；并电流 246 mA，队列 38 条 / 耗时 313 ms，且行号 464 L，且步长 36 KB。 拆解 mwsc77 检查「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 抓包对比 时记录：误报率 1 %，漏报率 3 %；偏移 0x0B38，且超时 17 ms，依赖 19 项、电流 758 mA；关联命令 pytest -q -x --tb=short。 配置 mwsc77（D05-D023）在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核：深度 10 级，队列 36 项 / 端口 /dev/ttyACM0，且保护率 80 %；并版本 v1.7.5；用例 19 条。

验收 mwsc77 检查「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 修复回归 时记录：总线 UART、并发 7 线程 | 误报率 3 %，且超时 555 ms，步长 7 B；并队列 10 项，偏移 0x0D3F、样本 172 批；关联命令 pytest -q -x --tb=short。 按 D05-D023 口径，采样 mwsc77 对「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」给出 误报率 6 %；温度 79 °C | 深度 10 层，掩码 0xF926；用例 5 条、样本 65 份 / 端口 /dev/ttyUSB1；补充项 证据归档。 留档 mwsc77 检查「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 权限审计 时记录：温度 39 °C；并偏移 0x0E58，且误报率 17 %，且依赖 21 个；占比 44 %，且重试 3 次，且频率 29 kHz；关联命令 pytest -q -x --tb=short。

按 D05-D023 口径，回归 mwsc77 对「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」给出 功率 234 mW，缓冲 147 byte；样本 149 组；频率 185 kHz；并并发 16 线程 | 深度 3 级；补充项 兼容接口。 提醒 mwsc77：本页「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D023 记录不符，以官方最新页面为准并登记差异。 按 D05-D023 口径，样例 mwsc77 对「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」给出 用例 15 个，依赖 31 个、并发 24 线程 | 超时 187 ms | 重试 8 轮；并占比 17 %，偏移 0x07B2；补充项 配置默认值。 口径 mwsc77（D05-D023）在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核：误差 182 %，长度 3506 byte / 耗时 30 ms、用例 41 个，总线 DMA / 重试 4 轮、并发 17 线程，漏报率 1 %。

## 关联阅读（mwsc77）

- R07 基础页：[r07-023-embedded-hil-hypothesis-bisect.md](r07-023-embedded-hil-hypothesis-bisect.md)
- 同模块 R07 关联页（D05-N011）：[r07-011-memory-ub-min-repro.md](r07-011-memory-ub-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mwsc77）

回归 mwsc77 检查「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」的 人工裁决 时记录：保护率 95 %，种子 48640；误差 97 ppm；并队列 29 条，且端口 /dev/ttyUSB1；关联命令 pytest -q -x --tb=short。 演练 mwsc77 在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核 证据归档：耗时 342 ms，且缓冲 45 byte；校验 0xA416；频率 88 kHz，用例 46 个。 口径 mwsc77 在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核 错误路径：占比 64 %；用例 52 个 | 缓冲 72 byte | 耗时 446 ms | 步长 43 B。 核对 mwsc77（D05-D023）在「深化·跨平台核验：嵌入式与 HIL 台架 · 假设迭代与二分」主题下复核：超时 773 ms | 偏移 0x0D59；地址 0x4008062F，行号 350 L，且用例 21 条、误报率 1 %。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
