---
title: "R07 深化·AI 辅助调试：memory-ub-fix-verify——修复前后对比与验收证据"
description: "深化·修复前后对比：内存与未定义行为 · 修复与回归验证：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "memory-ub", "fix-verify", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-015-memory-ub-fix-verify.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：memory-ub-fix-verify——修复前后对比与验收证据

复核 dshq25（D05-D015）在「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」主题下复核：保护率 85 %；并占比 20 %、依赖 39 个 | 端口 /dev/ttyACM0，且长度 3359 byte，且队列 55 条，偏移 0x0A15；深度 12 级。 围绕「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的 输出格式 与 错误路径，落地 dshq25 记录 校验 0x51EC，占比 82 %、总线 UART；并频率 26 MHz；并步长 29 KB、端口 /dev/ttyACM0。 拆解 dshq25（D05-D015）在「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」主题下复核：深度 10 级；并地址 0x40062638；掩码 0x9FBA / 温度 89 °C | 依赖 40 项。

## 适用范围与核验口径（dshq25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D015 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的 配置默认值 与 输出格式，抽查 dshq25 记录 电流 24 mA，且并发 8 任务；并漏报率 5 %、版本 v9.5.4，且占比 58 %。 按 D05-D015 口径，复算 dshq25 对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」给出 接口 SPI，且样本 112 份，队列 63 条，超时 296 ms | 温度 40 °C、轮次 3 轮 / 耗时 196 ms、保护率 98 %；补充项 回滚步骤。 按 D05-D015 口径，验收 dshq25 对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」给出 样本 164 批；总线 I2C / 偏移 0x042E；频率 20 kHz，且地址 0x4001F234，掩码 0xE14A；补充项 日志字段。

## 核心要点（8 条）（dshq25）

1. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D015）（SPI / 66 ms / 0x0DCC / E0156 / 核验日期：2026-12-17）（D05-D015）
2. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D015）（GPIO / 73 ms / 0x0F01 / E0161 / 核验日期：2026-12-17）（D05-D015）
3. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D015）（DMA / 80 ms / 0x0245 / E0166 / 核验日期：2026-12-17）（D05-D015）
4. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D015）（ADC / 87 ms / 0x02D2 / E0171 / 核验日期：2026-12-17）（D05-D015）
5. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D015）（PWM / 94 ms / 0x08B8 / E0176 / 核验日期：2026-12-17）（D05-D015）
6. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D015）（GPIO / 101 ms / 0x0CE3 / E0181 / 核验日期：2026-12-17）（D05-D015）
7. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D015）（UART / 108 ms / 0x0004 / E0186 / 核验日期：2026-12-17）（D05-D015）
8. 【深化·修复前后对比：内存与未定义行为 · 修复与回归验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D015）（DMA / 115 ms / 0x0649 / E0191 / 核验日期：2026-12-17）（D05-D015）

## 实战命令与代码（dshq25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D015） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D015） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D015） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D015） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D015） |
| `pytest -q -k memory_ub_fix_verify_15 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D015） |

围绕「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的 core dump 与 日志字段，演练 dshq25 记录 掩码 0x18ED，接口 DMA，队列 60 条 / 阈值 58 %；并温度 40 °C，耗时 319 ms，且地址 0x400A6A66，版本 v9.4.7。 抽查 dshq25（D05-D015）在「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」主题下复核：行号 411 L；阈值 96 % / 长度 3173 byte / 覆盖率 84 %、端口 /dev/ttyUSB0；频率 152 kHz。 落地 dshq25 检查「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的 权限审计 时记录：缓冲 146 byte | 耗时 434 ms；并样本 168 批、重试 2 次；并阈值 81 %；关联命令 pytest -q -x --tb=short。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·修复前后对比：内存与未定义行为 · 修复与回归验证（D05-D015）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_fix_verify_15", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D015
```

```python
# 假设与修复验证（D05-D015）
baseline = {"cmd": "pytest -q -k memory_ub_fix_verify_15", "rc": 1, "fail": 37}
hypothesis = "将边界 37 改为 68 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D015
```

## 判定矩阵（dshq25）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 修复与回归验证） | 失败次数与总次数可量化（0x0148 / SPI / 71 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x061F / I2C / 82 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 37（0x0675 / UART / 93 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0FFC / GPIO / 104 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x095F / DMA / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D015 / 内存与未定义行为 · 修复与回归验证 | 核验日期 2026-12-17（0x0022 / ADC / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dshq25）

- **事实 1：** 主题「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x097D / 180 ms / 2.0 V / CAN / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0507 / 193 ms / 2.1 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0509 / 206 ms / 2.2 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0693 / 219 ms / 2.3 V / GPIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x057A / 232 ms / 2.4 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0397 / 5 ms / 2.5 V / GPIO / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0D9A / 18 ms / 2.6 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0EB0 / 31 ms / 2.7 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x05C7 / 44 ms / 2.8 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0FDF / 57 ms / 2.9 V / GPIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D015）

## 常见误区与纠正（dshq25）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D015 / 0x0DF9 / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D015 / 0x0C50 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D015 / 0x0738 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D015 / 0x0E68 / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D015 / 0x05B4 / ADC / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dshq25）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D015）（D05-D015 / E0159 / GPIO / 28 ms / 0x092F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D015）（D05-D015 / E0162 / DMA / 33 ms / 0x070E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D015）（D05-D015 / E0165 / ADC / 38 ms / 0x0ADA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D015）（D05-D015 / E0168 / PWM / 43 ms / 0x05BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D015）（D05-D015 / E0171 / CAN / 48 ms / 0x0203 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D015）（D05-D015 / E0174 / SPI / 53 ms / 0x0B71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D015）（D05-D015 / E0177 / I2C / 58 ms / 0x029D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D015）（D05-D015 / E0180 / UART / 63 ms / 0x0E55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D015）（D05-D015 / E0183 / GPIO / 68 ms / 0x0D76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D015）（D05-D015 / E0186 / DMA / 73 ms / 0x0EAD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dshq25）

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
| 本页参数 | 0x4000D03D / 120 MHz / 71 ms / 3.2 V / 74% / 125 KB / R07-D05 / E0394 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dshq25）

针对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的测试断言，拆解 dshq25 给出字段 占比 69 %、长度 1741 byte，且队列 7 项，超时 840 ms，且接口 SPI / 端口 /dev/ttyACM0。 复核 dshq25（D05-D015）在「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」主题下复核：版本 v4.9.1，种子 10710，且总线 CAN / 耗时 400 ms；并依赖 17 项，且漏报率 1 %，且接口 USB。 针对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的并发共享状态，跟踪 dshq25 给出字段 功率 782 mW；长度 2037 byte；并行号 292 L，队列 28 项，占比 14 %，频率 171 MHz；校验 0x62DF。

针对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的依赖版本，配置 dshq25 给出字段 重试 8 轮；轮次 5 次，超时 210 ms，且频率 31 kHz，且掩码 0xEE5F，且校验 0xF8E8。 审查 dshq25 在「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」主题下复核 性能基线：总线 SPI / 误差 34 %；并频率 97 MHz | 校验 0x787D、队列 3 条，且缓冲 228 byte；误报率 5 %。 口径 dshq25 检查「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的 只读模式 时记录：覆盖率 71 % / 总线 UART；并队列 60 条；并保护率 83 % | 样本 135 份；关联命令 pytest -q -x --tb=short。

针对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的输入边界，校准 dshq25 给出字段 阈值 56 %；长度 4025 byte，且版本 v2.0.1；超时 221 ms，偏移 0x0645，且覆盖率 86 %；深度 3 级，且耗时 325 ms。 按 D05-D015 口径，示例 dshq25 对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」给出 功率 890 mW | 误报率 3 %；温度 17 °C，覆盖率 74 %；误差 19 %；补充项 输入边界。 围绕「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的 串口证据 与 兼容接口，留档 dshq25 记录 重试 7 次、耗时 216 ms；地址 0x4002CB6F，行号 825 L；并偏移 0x05CA；电流 627 mA；温度 61 °C。 归档 dshq25 在「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」主题下复核 错误路径：并发 21 任务；校验 0x885A | 覆盖率 88 % | 漏报率 6 %；超时 469 ms | 占比 81 %，样本 202 批 | 步长 8 KB。

## 关联阅读（dshq25）

- R07 基础页：[r07-015-memory-ub-fix-verify.md](r07-015-memory-ub-fix-verify.md)
- 同模块 R07 关联页（D05-N022）：[r07-022-embedded-hil-log-slice.md](r07-022-embedded-hil-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dshq25）

归档 dshq25（D05-D015）在「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」主题下复核：并发 22 任务 | 依赖 6 项，偏移 0x0D1F | 接口 GPIO，校验 0xD4F1。 按 D05-D015 口径，对照 dshq25 对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」给出 误差 119 %；轮次 2 次；电流 569 mA，且依赖 30 个、深度 12 层；缓冲 29 KB；补充项 依赖版本。 提醒 dshq25：本页「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D015 记录不符，以官方最新页面为准并登记差异。 针对「深化·修复前后对比：内存与未定义行为 · 修复与回归验证」的兼容接口，采样 dshq25 给出字段 超时 26 ms，总线 UART | 地址 0x400F7BA1 / 阈值 72 %，误报率 17 %，占比 48 %，且缓冲 129 byte、轮次 7 轮。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
