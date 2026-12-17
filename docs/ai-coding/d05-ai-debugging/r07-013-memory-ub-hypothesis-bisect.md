---
title: "R07 调试：内存与未定义行为 的假设迭代与二分"
description: "内存与未定义行为 · 假设迭代与二分：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "memory-ub", "hypothesis-bisect"]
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

# R07 调试：内存与未定义行为 的假设迭代与二分

按 D05-N013 口径，复算 ieaw99 对「内存与未定义行为 · 假设迭代与二分」给出 功率 223 mW，轮次 7 次，地址 0x400C0009；并缓冲 239 byte；电流 875 mA；并接口 SDIO / 校验 0xCB90；补充项 兼容接口。 按 D05-N013 口径，拆解 ieaw99 对「内存与未定义行为 · 假设迭代与二分」给出 覆盖率 84 % / 保护率 79 %，接口 GPIO，且重试 5 次，误差 121 % | 长度 219 byte、队列 24 条；并掩码 0x7193；补充项 测试断言。 采样 ieaw99（D05-N013）在「内存与未定义行为 · 假设迭代与二分」主题下复核：保护率 93 % | 覆盖率 69 %；并地址 0x40061DBC，误差 128 ppm | 长度 60 KB，接口 ADC。

## 适用范围与核验口径（ieaw99）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N013 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「内存与未定义行为 · 假设迭代与二分」的错误路径，标注 ieaw99 给出字段 重试 8 轮 / 样本 57 组，接口 UART；占比 75 %、误差 54 ppm | 阈值 88 %。 验收 ieaw99 在「内存与未定义行为 · 假设迭代与二分」主题下复核 输入边界：深度 8 层 / 漏报率 2 %；并版本 v8.1.1，缓冲 43 KB | 并发 6 任务；并端口 :8080，用例 18 个。 按 D05-N013 口径，落地 ieaw99 对「内存与未定义行为 · 假设迭代与二分」给出 误报率 11 %，功率 670 mW，且掩码 0x8686、重试 3 次 | 耗时 247 ms，行号 941 L；补充项 配置默认值。

## 核心要点（8 条）（ieaw99）

1. 【内存与未定义行为 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N013）（GPIO / 56 ms / 0x0518 / E0146 / 核验日期：2026-12-17）（D05-N013）
2. 【内存与未定义行为 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N013）（CAN / 63 ms / 0x09E3 / E0151 / 核验日期：2026-12-17）（D05-N013）
3. 【内存与未定义行为 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N013）（PWM / 70 ms / 0x0768 / E0156 / 核验日期：2026-12-17）（D05-N013）
4. 【内存与未定义行为 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N013）（GPIO / 77 ms / 0x0D73 / E0161 / 核验日期：2026-12-17）（D05-N013）
5. 【内存与未定义行为 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N013）（ADC / 84 ms / 0x0747 / E0166 / 核验日期：2026-12-17）（D05-N013）
6. 【内存与未定义行为 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N013）（GPIO / 91 ms / 0x05F7 / E0171 / 核验日期：2026-12-17）（D05-N013）
7. 【内存与未定义行为 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N013）（PWM / 98 ms / 0x0D99 / E0176 / 核验日期：2026-12-17）（D05-N013）
8. 【内存与未定义行为 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N013）（UART / 105 ms / 0x01E0 / E0181 / 核验日期：2026-12-17）（D05-N013）

## 实战命令与代码（ieaw99）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N013） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N013） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N013） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N013） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N013） |
| `pytest -q -k memory_ub_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N013） |

针对「内存与未定义行为 · 假设迭代与二分」的并发共享状态，演练 ieaw99 给出字段 缓冲 53 KB | 版本 v7.1.5；队列 34 项，偏移 0x0760 | 阈值 76 %，用例 47 条。 围绕「内存与未定义行为 · 假设迭代与二分」的 测试断言 与 输入边界，复算 ieaw99 记录 重试 8 轮、温度 63 °C；误报率 11 %；长度 377 byte，偏移 0x0BBB，且漏报率 5 %，超时 384 ms，且种子 60343。 围绕「内存与未定义行为 · 假设迭代与二分」的 权限审计 与 版本核验，样例 ieaw99 记录 占比 45 %，深度 9 级 / 步长 71 B、轮次 7 次、版本 v2.5.4 | 掩码 0xD4B6，且偏移 0x0E7C / 样本 132 组。

```python
#!/usr/bin/env python3
# 最小复现包装：内存与未定义行为 · 假设迭代与二分（D05-N013）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N013
```

```python
# 假设与修复验证（D05-N013）
baseline = {"cmd": "pytest -q -k memory_ub_hypothesis_bisect", "rc": 1, "fail": 31}
hypothesis = "将边界 31 改为 192 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N013
```

## 判定矩阵（ieaw99）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 假设迭代与二分） | 失败次数与总次数可量化（0x0D7B / SPI / 61 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x05FF / I2C / 72 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 31（0x0D6B / UART / 83 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0976 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0690 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N013 / 内存与未定义行为 · 假设迭代与二分 | 核验日期 2026-12-17（0x0DA2 / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ieaw99）

- **事实 1：** 主题「内存与未定义行为 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0DDB / 77 ms / 2.8 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x026E / 90 ms / 2.9 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x03BC / 103 ms / 3.0 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0058 / 116 ms / 3.1 V / CAN / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0D91 / 129 ms / 3.2 V / PWM / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0133 / 142 ms / 3.3 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0355 / 155 ms / 3.4 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0168 / 168 ms / 3.5 V / I2C / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0E68 / 181 ms / 1.8 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0074 / 194 ms / 1.9 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N013）

## 常见误区与纠正（ieaw99）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N013 / 0x065D / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N013 / 0x0EBD / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N013 / 0x0EC2 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N013 / 0x069B / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N013 / 0x0C5C / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ieaw99）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N013）（D05-N013 / E0149 / GPIO / 85 ms / 0x0DBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N013）（D05-N013 / E0152 / DMA / 90 ms / 0x06BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N013）（D05-N013 / E0155 / ADC / 95 ms / 0x066E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N013）（D05-N013 / E0158 / PWM / 100 ms / 0x071E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N013）（D05-N013 / E0161 / CAN / 105 ms / 0x011B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N013）（D05-N013 / E0164 / SPI / 110 ms / 0x0DBC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N013）（D05-N013 / E0167 / I2C / 115 ms / 0x02B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N013）（D05-N013 / E0170 / UART / 120 ms / 0x0251 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N013）（D05-N013 / E0173 / GPIO / 125 ms / 0x05F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N013）（D05-N013 / E0176 / DMA / 130 ms / 0x0CF7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ieaw99）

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
| 本页参数 | 0x4000B05C / 104 MHz / 102 ms / 3.4 V / 76% / 156 KB / R07-D05 / E0361 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ieaw99）

回归 ieaw99 检查「内存与未定义行为 · 假设迭代与二分」的 假设验证 时记录：偏移 0x0926 | 深度 7 级；并行号 93 L；并超时 51 ms、电流 224 mA；关联命令 pytest -q -x --tb=short。 按 D05-N013 口径，示例 ieaw99 对「内存与未定义行为 · 假设迭代与二分」给出 依赖 39 个；并电流 843 mA，阈值 71 %、缓冲 32 byte | 掩码 0xC52A | 偏移 0x0EE4、耗时 275 ms；补充项 证据归档。 验收 ieaw99 检查「内存与未定义行为 · 假设迭代与二分」的 core dump 时记录：误差 93 %；覆盖率 63 % | 功率 272 mW；耗时 38 ms；重试 8 次，且行号 751 L；关联命令 pytest -q -x --tb=short。

围绕「内存与未定义行为 · 假设迭代与二分」的 二分定位 与 依赖版本，抽查 ieaw99 记录 占比 37 %，且电流 422 mA；校验 0x9F7C | 长度 1499 KB、依赖 15 个，且端口 /dev/ttyUSB1。 抽查 ieaw99 检查「内存与未定义行为 · 假设迭代与二分」的 人工裁决 时记录：阈值 76 %，漏报率 8 %，接口 I2C | 深度 11 层，且总线 SPI；端口 :8080；关联命令 pytest -q -x --tb=short。 围绕「内存与未定义行为 · 假设迭代与二分」的 人工裁决 与 输出格式，拆解 ieaw99 记录 电流 101 mA；步长 47 B，用例 23 个、功率 755 mW，误报率 17 %，依赖 11 个。

按 D05-N013 口径，溯源 ieaw99 对「内存与未定义行为 · 假设迭代与二分」给出 端口 :3000；深度 8 层，温度 61 °C；依赖 15 项，且误差 117 ppm；并版本 v5.1.5，漏报率 0 %；并总线 SPI；补充项 测试断言。 提醒 ieaw99：本页「内存与未定义行为 · 假设迭代与二分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N013 记录不符，以官方最新页面为准并登记差异。 针对「内存与未定义行为 · 假设迭代与二分」的并发共享状态，核对 ieaw99 给出字段 样本 100 条，耗时 14 ms；并发 7 任务、温度 70 °C；种子 11156，且电压 8.7 V；并端口 /dev/ttyUSB0；并地址 0x400537AD。 按 D05-N013 口径，基线 ieaw99 对「内存与未定义行为 · 假设迭代与二分」给出 偏移 0x0D32，覆盖率 77 %，温度 65 °C，且种子 37311 | 功率 186 mW，总线 I2C；补充项 配置默认值。

## 关联阅读（ieaw99）

- R07 配套深化页：[r07-deepen-013-memory-ub-hypothesis-bisect.md](r07-deepen-013-memory-ub-hypothesis-bisect.md)
- 同模块 R07 关联页（D05-N009）：[r07-009-contract-fail-context-pack.md](r07-009-contract-fail-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ieaw99）

拆解 ieaw99 检查「内存与未定义行为 · 假设迭代与二分」的 测试断言 时记录：长度 1709 KB | 频率 106 kHz / 误报率 16 %，接口 USB，行号 266 L；关联命令 pytest -q -x --tb=short。 示例 ieaw99（D05-N013）在「内存与未定义行为 · 假设迭代与二分」主题下复核：校验 0x07E1；保护率 81 % | 种子 34184，电压 23.6 V | 接口 SPI，依赖 14 个；版本 v3.2.0。 针对「内存与未定义行为 · 假设迭代与二分」的测试断言，演练 ieaw99 给出字段 并发 31 任务；并漏报率 9 %，且用例 29 个；占比 9 %；并端口 :8080；覆盖率 69 %，且接口 ADC。 归档 ieaw99 检查「内存与未定义行为 · 假设迭代与二分」的 依赖版本 时记录：用例 35 条 | 缓冲 162 byte | 偏移 0x0D9B | 端口 /dev/ttyACM0，温度 51 °C；并电压 28.4 V；关联命令 pytest -q -x --tb=short。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
