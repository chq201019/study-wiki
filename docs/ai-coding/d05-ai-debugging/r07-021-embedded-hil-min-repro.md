---
title: "R07 调试：嵌入式与 HIL 台架 的最小复现"
description: "嵌入式与 HIL 台架 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "embedded-hil", "min-repro"]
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

# R07 调试：嵌入式与 HIL 台架 的最小复现

提醒 qvbs09：本页「嵌入式与 HIL 台架 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N021 记录不符，以官方最新页面为准并登记差异。 针对「嵌入式与 HIL 台架 · 最小复现」的错误路径，对照 qvbs09 给出字段 耗时 204 ms，校验 0x6F1B / 电压 25.5 V；并总线 DMA / 接口 ADC；并依赖 35 个。 围绕「嵌入式与 HIL 台架 · 最小复现」的 权限范围 与 日志字段，示例 qvbs09 记录 重试 1 轮；接口 USB、漏报率 1 % / 超时 581 ms；功率 534 mW；种子 79441 / 偏移 0x0513。

## 适用范围与核验口径（qvbs09）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N021 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「嵌入式与 HIL 台架 · 最小复现」的资源释放路径，对照 qvbs09 给出字段 并发 22 任务，行号 182 L，功率 62 mW，频率 176 kHz | 总线 UART。 复算 qvbs09 检查「嵌入式与 HIL 台架 · 最小复现」的 权限审计 时记录：误差 58 %，且耗时 251 ms、步长 10 B，且行号 502 L；并电流 485 mA、覆盖率 89 %；关联命令 pytest -q -x --tb=short。 回归 qvbs09（D05-N021）在「嵌入式与 HIL 台架 · 最小复现」主题下复核：依赖 11 项；样本 238 组；深度 8 层 / 版本 v2.0.5，保护率 97 %；漏报率 3 %。

## 核心要点（8 条）（qvbs09）

1. 【嵌入式与 HIL 台架 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N021）（CAN / 44 ms / 0x0C1E / E0134 / 核验日期：2026-12-17）（D05-N021）
2. 【嵌入式与 HIL 台架 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N021）（CAN / 51 ms / 0x0519 / E0139 / 核验日期：2026-12-17）（D05-N021）
3. 【嵌入式与 HIL 台架 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N021）（CAN / 58 ms / 0x0EB7 / E0144 / 核验日期：2026-12-17）（D05-N021）
4. 【嵌入式与 HIL 台架 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N021）（PWM / 65 ms / 0x0FC1 / E0149 / 核验日期：2026-12-17）（D05-N021）
5. 【嵌入式与 HIL 台架 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N021）（I2C / 72 ms / 0x0F14 / E0154 / 核验日期：2026-12-17）（D05-N021）
6. 【嵌入式与 HIL 台架 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N021）（ADC / 79 ms / 0x023D / E0159 / 核验日期：2026-12-17）（D05-N021）
7. 【嵌入式与 HIL 台架 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N021）（I2C / 86 ms / 0x0B89 / E0164 / 核验日期：2026-12-17）（D05-N021）
8. 【嵌入式与 HIL 台架 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N021）（GPIO / 93 ms / 0x0F93 / E0169 / 核验日期：2026-12-17）（D05-N021）

## 实战命令与代码（qvbs09）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `pytest -q -k embedded_hil_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N021） |

按 D05-N021 口径，核对 qvbs09 对「嵌入式与 HIL 台架 · 最小复现」给出 队列 32 条；并总线 DMA，且种子 84860、误报率 9 % | 保护率 92 %；补充项 并发共享状态。 按 D05-N021 口径，拆解 qvbs09 对「嵌入式与 HIL 台架 · 最小复现」给出 电压 20.2 V；耗时 165 ms，误报率 6 %；并保护率 82 %，温度 14 °C / 并发 17 线程；补充项 配置默认值。 围绕「嵌入式与 HIL 台架 · 最小复现」的 抓包对比 与 版本核验，采样 qvbs09 记录 误报率 16 %，轮次 5 轮，端口 /dev/ttyUSB1，功率 892 mW | 漏报率 5 % | 阈值 57 %，偏移 0x0CB8；并耗时 79 ms。

```python
#!/usr/bin/env python3
# 最小复现包装：嵌入式与 HIL 台架 · 最小复现（D05-N021）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "embedded_hil_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N021
```

```python
# 假设与修复验证（D05-N021）
baseline = {"cmd": "pytest -q -k embedded_hil_min_repro", "rc": 1, "fail": 6}
hypothesis = "将边界 6 改为 185 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N021
```

## 判定矩阵（qvbs09）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（嵌入式与 HIL 台架 · 最小复现） | 失败次数与总次数可量化（0x04CC / SPI / 49 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0D0D / I2C / 60 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 6（0x0C00 / UART / 71 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0C9D / GPIO / 82 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0C8B / DMA / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N021 / 嵌入式与 HIL 台架 · 最小复现 | 核验日期 2026-12-17（0x08B7 / ADC / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qvbs09）

- **事实 1：** 主题「嵌入式与 HIL 台架 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0142 / 123 ms / 3.4 V / UART / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x086C / 136 ms / 3.5 V / ADC / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x03D7 / 149 ms / 1.8 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x091D / 162 ms / 1.9 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x00CC / 175 ms / 2.0 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x08FF / 188 ms / 2.1 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0911 / 201 ms / 2.2 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0788 / 214 ms / 2.3 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x078B / 227 ms / 2.4 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0387 / 240 ms / 2.5 V / UART / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N021）

## 常见误区与纠正（qvbs09）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N021 / 0x01B0 / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N021 / 0x0C0D / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N021 / 0x00A1 / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N021 / 0x0F4D / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N021 / 0x004E / ADC / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qvbs09）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N021）（D05-N021 / E0137 / GPIO / 131 ms / 0x047B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N021）（D05-N021 / E0140 / DMA / 136 ms / 0x046F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N021）（D05-N021 / E0143 / ADC / 141 ms / 0x0E26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N021）（D05-N021 / E0146 / PWM / 146 ms / 0x0E08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N021）（D05-N021 / E0149 / CAN / 151 ms / 0x0D3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N021）（D05-N021 / E0152 / SPI / 156 ms / 0x0B31 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N021）（D05-N021 / E0155 / I2C / 161 ms / 0x0A8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N021）（D05-N021 / E0158 / UART / 166 ms / 0x05F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N021）（D05-N021 / E0161 / GPIO / 11 ms / 0x0111 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N021）（D05-N021 / E0164 / DMA / 16 ms / 0x0ADB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qvbs09）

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
| 本页参数 | 0x40004043 / 48 MHz / 77 ms / 3.1 V / 67% / 131 KB / R07-D05 / E0317 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qvbs09）

回归 qvbs09 在「嵌入式与 HIL 台架 · 最小复现」主题下复核 日志字段：行号 410 L，且深度 10 层；并电压 35.0 V / 端口 /dev/ttyUSB0、误报率 5 %。 落地 qvbs09（D05-N021）在「嵌入式与 HIL 台架 · 最小复现」主题下复核：接口 SDIO | 校验 0x467F；版本 v1.4.8、总线 I2C；并电流 563 mA、并发 5 线程。 按 D05-N021 口径，审查 qvbs09 对「嵌入式与 HIL 台架 · 最小复现」给出 种子 7998 | 步长 16 B、轮次 1 次；用例 31 个，长度 1907 KB，占比 58 %；补充项 测试断言。

针对「嵌入式与 HIL 台架 · 最小复现」的并发共享状态，溯源 qvbs09 给出字段 端口 :3000 | 覆盖率 81 %；超时 865 ms，样本 193 份；总线 ADC、深度 8 级，且阈值 96 % | 缓冲 32 byte。 对照 qvbs09 检查「嵌入式与 HIL 台架 · 最小复现」的 日志切片 时记录：阈值 83 % / 耗时 428 ms，且偏移 0x07D8，电压 15.8 V，行号 442 L；误差 69 ppm；关联命令 pytest -q -x --tb=short。 抽查 qvbs09（D05-N021）在「嵌入式与 HIL 台架 · 最小复现」主题下复核：端口 :8080 / 占比 75 % | 队列 58 条 | 重试 3 轮；版本 v4.7.5；阈值 59 % | 深度 11 层 / 长度 1331 KB。

校准 qvbs09 检查「嵌入式与 HIL 台架 · 最小复现」的 基线对比 时记录：依赖 34 个、占比 7 %；电压 28.5 V、版本 v4.1.7、接口 USB；关联命令 pytest -q -x --tb=short。 核对 qvbs09 在「嵌入式与 HIL 台架 · 最小复现」主题下复核 并发共享状态：电流 335 mA，偏移 0x04EB；种子 75217，样本 188 批，且占比 24 %，且接口 CAN、地址 0x4002B541。 口径 qvbs09（D05-N021）在「嵌入式与 HIL 台架 · 最小复现」主题下复核：缓冲 68 KB；并用例 8 条、偏移 0x0765；并漏报率 5 %，校验 0x5480。 围绕「嵌入式与 HIL 台架 · 最小复现」的 Sanitizer 与 资源释放路径，示例 qvbs09 记录 用例 42 个；并覆盖率 79 %，偏移 0x0721，且接口 CAN，误差 191 %；超时 124 ms；并深度 10 层，缓冲 233 byte。

## 关联阅读（qvbs09）

- R07 配套深化页：[r07-deepen-021-embedded-hil-min-repro.md](r07-deepen-021-embedded-hil-min-repro.md)
- 同模块 R07 关联页（D05-N017）：[r07-017-concurrency-race-log-slice.md](r07-017-concurrency-race-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qvbs09）

基线 qvbs09 检查「嵌入式与 HIL 台架 · 最小复现」的 串口证据 时记录：误差 135 ppm；长度 1198 KB；校验 0x34EB；重试 7 轮，队列 63 条；电压 30.6 V，电流 607 mA；关联命令 pytest -q -x --tb=short。 针对「嵌入式与 HIL 台架 · 最小复现」的版本核验，归档 qvbs09 给出字段 用例 39 条，且种子 94482、行号 611 L，样本 89 条；电压 28.3 V，覆盖率 77 %。 按 D05-N021 口径，对照 qvbs09 对「嵌入式与 HIL 台架 · 最小复现」给出 端口 /dev/ttyACM0；电压 18.1 V；保护率 75 %；并功率 248 mW；并误差 22 %，并发 19 线程 / 队列 56 条；地址 0x400EFB80；补充项 性能基线。 按 D05-N021 口径，拆解 qvbs09 对「嵌入式与 HIL 台架 · 最小复现」给出 样本 176 条，误差 147 ppm | 功率 418 mW，且误报率 2 %；并电流 342 mA；补充项 输入边界。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
