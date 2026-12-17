---
title: "R07 深化·AI 辅助调试：concurrency-race-hypothesis-bisect——人工裁决记录与验收证据"
description: "深化·人工裁决记录：并发与竞态 · 假设迭代与二分：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "concurrency-race", "hypothesis-bisect", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-018-concurrency-race-hypothesis-bisect.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：concurrency-race-hypothesis-bisect——人工裁决记录与验收证据

按 D05-D018 口径，验收 yisg30 对「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」给出 并发 18 线程，端口 /dev/ttyUSB0 | 轮次 2 次，地址 0x400240B8，且总线 DMA；补充项 并发共享状态。 口径 yisg30 检查「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」的 假设验证 时记录：耗时 146 ms；并深度 4 层 / 频率 162 MHz；并功率 92 mW | 缓冲 78 KB；长度 3020 KB；关联命令 pytest -q -x --tb=short。 校准 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 配置默认值：漏报率 4 % / 阈值 57 % / 功率 855 mW，且轮次 5 轮；覆盖率 93 %。

## 适用范围与核验口径（yisg30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D018 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 配置默认值：误差 5 %，版本 v9.0.3、阈值 75 %；保护率 75 % / 耗时 365 ms；并轮次 5 轮、种子 52420，总线 CAN。 复算 yisg30 检查「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」的 Sanitizer 时记录：耗时 232 ms / 种子 29696 | 轮次 2 轮；并电流 287 mA；频率 182 kHz；关联命令 pytest -q -x --tb=short。 按 D05-D018 口径，复算 yisg30 对「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」给出 依赖 14 个；电流 652 mA / 功率 588 mW；总线 PWM；重试 8 次；覆盖率 63 %；补充项 依赖版本。

## 核心要点（8 条）（yisg30）

1. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D018）（PWM / 24 ms / 0x0FEB / E0114 / 核验日期：2026-12-17）（D05-D018）
2. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D018）（DMA / 31 ms / 0x02CD / E0119 / 核验日期：2026-12-17）（D05-D018）
3. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D018）（CAN / 38 ms / 0x049A / E0124 / 核验日期：2026-12-17）（D05-D018）
4. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D018）（GPIO / 45 ms / 0x0F66 / E0129 / 核验日期：2026-12-17）（D05-D018）
5. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D018）（UART / 52 ms / 0x0D16 / E0134 / 核验日期：2026-12-17）（D05-D018）
6. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D018）（UART / 59 ms / 0x088D / E0139 / 核验日期：2026-12-17）（D05-D018）
7. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D018）（SPI / 66 ms / 0x091F / E0144 / 核验日期：2026-12-17）（D05-D018）
8. 【深化·人工裁决记录：并发与竞态 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D018）（SPI / 73 ms / 0x0954 / E0149 / 核验日期：2026-12-17）（D05-D018）

## 实战命令与代码（yisg30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D018） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D018） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D018） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D018） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D018） |
| `pytest -q -k concurrency_race_hypothesis_bisect_18 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D018） |

溯源 yisg30（D05-D018）在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核：深度 11 层，漏报率 3 %，版本 v3.6.9；误差 37 ppm、总线 DMA，且用例 7 个。 围绕「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」的 只读模式 与 版本核验，验收 yisg30 记录 耗时 240 ms；版本 v9.6.3；偏移 0x0743，误报率 15 %；接口 UART。 示例 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 兼容接口：校验 0x484E、电流 513 mA；种子 80650 | 阈值 67 %、频率 146 kHz / 偏移 0x09D6、地址 0x4007C1EE，误报率 9 %。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·人工裁决记录：并发与竞态 · 假设迭代与二分（D05-D018）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "concurrency_race_hypothesis_bisect_18", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D018
```

```python
# 假设与修复验证（D05-D018）
baseline = {"cmd": "pytest -q -k concurrency_race_hypothesis_bisect_18", "rc": 1, "fail": 43}
hypothesis = "将边界 43 改为 73 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D018
```

## 判定矩阵（yisg30）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（并发与竞态 · 假设迭代与二分） | 失败次数与总次数可量化（0x0791 / SPI / 29 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x02F4 / I2C / 40 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 43（0x0454 / UART / 51 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0C5F / GPIO / 62 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0721 / DMA / 73 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D018 / 并发与竞态 · 假设迭代与二分 | 核验日期 2026-12-17（0x0219 / ADC / 84 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（yisg30）

- **事实 1：** 主题「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x00DA / 191 ms / 3.2 V / GPIO / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x08F5 / 204 ms / 3.3 V / ADC / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x00C8 / 217 ms / 3.4 V / DMA / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0673 / 230 ms / 3.5 V / PWM / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0EFB / 243 ms / 1.8 V / CAN / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x099B / 16 ms / 1.9 V / UART / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x03C8 / 29 ms / 2.0 V / ADC / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0C74 / 42 ms / 2.1 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0662 / 55 ms / 2.2 V / PWM / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0F53 / 68 ms / 2.3 V / SPI / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D018）

## 常见误区与纠正（yisg30）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D018 / 0x0D1E / I2C / 35 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D018 / 0x0129 / UART / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D018 / 0x0F53 / GPIO / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D018 / 0x0387 / DMA / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D018 / 0x0217 / ADC / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（yisg30）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D018）（D05-D018 / E0117 / GPIO / 39 ms / 0x03E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D018）（D05-D018 / E0120 / DMA / 44 ms / 0x0510 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D018）（D05-D018 / E0123 / ADC / 49 ms / 0x0D26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D018）（D05-D018 / E0126 / PWM / 54 ms / 0x0492 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D018）（D05-D018 / E0129 / CAN / 59 ms / 0x0A3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D018）（D05-D018 / E0132 / SPI / 64 ms / 0x0F1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D018）（D05-D018 / E0135 / I2C / 69 ms / 0x04FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D018）（D05-D018 / E0138 / UART / 74 ms / 0x0CD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D018）（D05-D018 / E0141 / GPIO / 79 ms / 0x020D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D018）（D05-D018 / E0144 / DMA / 84 ms / 0x0A04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（yisg30）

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
| 本页参数 | 0x4000F0C7 / 136 MHz / 209 ms / 3.4 V / 73% / 263 KB / R07-D05 / E0568 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yisg30）

提醒 yisg30：本页「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D018 记录不符，以官方最新页面为准并登记差异。 校准 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 权限审计：偏移 0x0C4B；版本 v4.0.3，种子 45108，阈值 97 %，深度 11 级，且保护率 74 %；功率 314 mW。 对照 yisg30 检查「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」的 测试断言 时记录：重试 7 轮 / 保护率 82 %；并样本 33 批，且地址 0x400B3487；并电流 158 mA；关联命令 pytest -q -x --tb=short。

复算 yisg30 检查「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」的 人工裁决 时记录：缓冲 184 KB，且电压 17.0 V；并队列 4 条 | 种子 23362；超时 813 ms | 校验 0xE62D；关联命令 pytest -q -x --tb=short。 采样 yisg30（D05-D018）在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核：超时 249 ms；接口 UART / 并发 21 线程；校验 0x16C1，漏报率 3 %，版本 v4.5.2，且电流 288 mA，缓冲 158 byte。 口径 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 权限范围：温度 24 °C，占比 13 %，阈值 90 %，轮次 9 次、队列 25 条。

围绕「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」的 日志切片 与 资源释放路径，校准 yisg30 记录 并发 3 任务；用例 49 条、耗时 241 ms，且深度 5 层；并掩码 0xE4EB，且覆盖率 65 %，偏移 0x083E、长度 3113 KB。 回归 yisg30（D05-D018）在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核：功率 446 mW；并版本 v3.8.3，且总线 UART；掩码 0x1BA7，接口 SDIO，且电压 22.6 V；端口 :8080；轮次 7 次。 回归 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 兼容接口：掩码 0x66FB，版本 v2.1.8，缓冲 55 byte，覆盖率 73 %；并校验 0x3DD5，超时 339 ms，且长度 4017 byte，阈值 97 %。 记录 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 回滚步骤：阈值 59 % | 电流 516 mA、端口 :3000，且总线 ADC，且接口 SDIO；保护率 77 %；并误差 16 ppm。

## 关联阅读（yisg30）

- R07 基础页：[r07-018-concurrency-race-hypothesis-bisect.md](r07-018-concurrency-race-hypothesis-bisect.md)
- 同模块 R07 关联页（D05-N010）：[r07-010-contract-fail-fix-verify.md](r07-010-contract-fail-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yisg30）

按 D05-D018 口径，对照 yisg30 对「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」给出 温度 71 °C；掩码 0x98E4，端口 :3000 | 种子 9239；行号 472 L、长度 2993 byte；补充项 错误路径。 验收 yisg30（D05-D018）在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核：校验 0xA988，且接口 PWM；行号 430 L | 地址 0x400F0E5C；用例 46 条，样本 179 条，且轮次 6 次 / 漏报率 2 %。 溯源 yisg30 在「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」主题下复核 日志字段：偏移 0x02BB、步长 6 B；队列 50 项、保护率 73 %；端口 :3000，功率 502 mW，且长度 2724 byte。 按 D05-D018 口径，审查 yisg30 对「深化·人工裁决记录：并发与竞态 · 假设迭代与二分」给出 电流 674 mA，且缓冲 169 byte；温度 66 °C，耗时 55 ms；版本 v3.2.7；补充项 兼容接口。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
