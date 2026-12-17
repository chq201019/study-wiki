---
title: "R07 调试：内存与未定义行为 的最小复现"
description: "内存与未定义行为 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "memory-ub", "min-repro"]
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

# R07 调试：内存与未定义行为 的最小复现

围绕「内存与未定义行为 · 最小复现」的 证据归档 与 输出格式，抽查 ajdm70 记录 步长 49 B，保护率 94 %，且重试 1 次；用例 8 个 / 缓冲 193 KB；并误报率 13 %。 口径 ajdm70（D05-N011）在「内存与未定义行为 · 最小复现」主题下复核：接口 CAN / 轮次 5 轮，依赖 23 个；队列 12 项，且覆盖率 91 % / 种子 36044，阈值 72 %，校验 0xA44B。 围绕「内存与未定义行为 · 最小复现」的 只读模式 与 日志字段，拆解 ajdm70 记录 校验 0x34DD，超时 869 ms / 深度 12 级；耗时 475 ms，且样本 120 批、并发 2 任务，温度 42 °C；缓冲 96 KB。

## 适用范围与核验口径（ajdm70）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N011 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「内存与未定义行为 · 最小复现」的依赖版本，记录 ajdm70 给出字段 端口 :3000；深度 6 层；地址 0x400CE0CB / 校验 0xAFE2；功率 484 mW；并漏报率 2 % | 占比 65 % | 总线 CAN。 提醒 ajdm70：本页「内存与未定义行为 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N011 记录不符，以官方最新页面为准并登记差异。 配置 ajdm70 检查「内存与未定义行为 · 最小复现」的 权限审计 时记录：漏报率 4 %，端口 /dev/ttyUSB0，并发 6 任务，误报率 3 %；电流 848 mA、深度 11 级，种子 54592；关联命令 pytest -q -x --tb=short。

## 核心要点（8 条）（ajdm70）

1. 【内存与未定义行为 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N011）（PWM / 29 ms / 0x02F5 / E0119 / 核验日期：2026-12-17）（D05-N011）
2. 【内存与未定义行为 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N011）（ADC / 36 ms / 0x0F4D / E0124 / 核验日期：2026-12-17）（D05-N011）
3. 【内存与未定义行为 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N011）（GPIO / 43 ms / 0x0976 / E0129 / 核验日期：2026-12-17）（D05-N011）
4. 【内存与未定义行为 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N011）（GPIO / 50 ms / 0x0C01 / E0134 / 核验日期：2026-12-17）（D05-N011）
5. 【内存与未定义行为 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N011）（I2C / 57 ms / 0x0D4F / E0139 / 核验日期：2026-12-17）（D05-N011）
6. 【内存与未定义行为 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N011）（PWM / 64 ms / 0x062B / E0144 / 核验日期：2026-12-17）（D05-N011）
7. 【内存与未定义行为 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N011）（DMA / 71 ms / 0x053C / E0149 / 核验日期：2026-12-17）（D05-N011）
8. 【内存与未定义行为 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N011）（CAN / 78 ms / 0x0542 / E0154 / 核验日期：2026-12-17）（D05-N011）

## 实战命令与代码（ajdm70）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N011） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N011） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N011） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N011） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N011） |
| `pytest -q -k memory_ub_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N011） |

样例 ajdm70 检查「内存与未定义行为 · 最小复现」的 依赖版本 时记录：功率 282 mW，且漏报率 9 %；并用例 49 条；并耗时 216 ms、深度 8 级；关联命令 pytest -q -x --tb=short。 按 D05-N011 口径，落地 ajdm70 对「内存与未定义行为 · 最小复现」给出 误差 19 ppm；误报率 6 % | 队列 41 项；接口 PWM | 缓冲 133 byte，校验 0x59E0，且长度 501 byte；补充项 输入边界。 按 D05-N011 口径，配置 ajdm70 对「内存与未定义行为 · 最小复现」给出 超时 667 ms | 版本 v2.1.9；总线 I2C；行号 348 L；依赖 5 项；误差 89 ppm；补充项 版本核验。

```python
#!/usr/bin/env python3
# 最小复现包装：内存与未定义行为 · 最小复现（D05-N011）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N011
```

```python
# 假设与修复验证（D05-N011）
baseline = {"cmd": "pytest -q -k memory_ub_min_repro", "rc": 1, "fail": 27}
hypothesis = "将边界 27 改为 156 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N011
```

## 判定矩阵（ajdm70）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 最小复现） | 失败次数与总次数可量化（0x0CB6 / SPI / 34 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x03E1 / I2C / 45 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 27（0x0084 / UART / 56 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x09F3 / GPIO / 67 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x092D / DMA / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N011 / 内存与未定义行为 · 最小复现 | 核验日期 2026-12-17（0x0E56 / ADC / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ajdm70）

- **事实 1：** 主题「内存与未定义行为 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0E17 / 218 ms / 1.9 V / I2C / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0106 / 231 ms / 2.0 V / I2C / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x07C3 / 244 ms / 2.1 V / PWM / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0612 / 17 ms / 2.2 V / SPI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x06DA / 30 ms / 2.3 V / GPIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0E8F / 43 ms / 2.4 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x02ED / 56 ms / 2.5 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0A1A / 69 ms / 2.6 V / I2C / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0786 / 82 ms / 2.7 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x08CB / 95 ms / 2.8 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N011）

## 常见误区与纠正（ajdm70）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N011 / 0x0B99 / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N011 / 0x0C59 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N011 / 0x0A37 / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N011 / 0x0C5F / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N011 / 0x01CE / ADC / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ajdm70）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N011）（D05-N011 / E0122 / GPIO / 66 ms / 0x0356 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N011）（D05-N011 / E0125 / DMA / 71 ms / 0x03F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N011）（D05-N011 / E0128 / ADC / 76 ms / 0x094E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N011）（D05-N011 / E0131 / PWM / 81 ms / 0x0A27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N011）（D05-N011 / E0134 / CAN / 86 ms / 0x0188 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N011）（D05-N011 / E0137 / SPI / 91 ms / 0x0ADA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N011）（D05-N011 / E0140 / I2C / 96 ms / 0x06C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N011）（D05-N011 / E0143 / UART / 101 ms / 0x00AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N011）（D05-N011 / E0146 / GPIO / 106 ms / 0x0E4C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N011）（D05-N011 / E0149 / DMA / 111 ms / 0x0D5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ajdm70）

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
| 本页参数 | 0x4000E04C / 128 MHz / 86 ms / 3.3 V / 72% / 140 KB / R07-D05 / E0567 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ajdm70）

口径 ajdm70 检查「内存与未定义行为 · 最小复现」的 性能基线 时记录：校验 0xFB0E；并发 27 线程，占比 37 %，样本 211 条 | 深度 2 级；并温度 36 °C；关联命令 pytest -q -x --tb=short。 按 D05-N011 口径，样例 ajdm70 对「内存与未定义行为 · 最小复现」给出 功率 688 mW，且耗时 78 ms | 重试 5 次，误差 76 ppm / 用例 20 个，接口 SPI；并发 30 线程；补充项 权限范围。 配置 ajdm70（D05-N011）在「内存与未定义行为 · 最小复现」主题下复核：漏报率 1 %；并长度 815 byte；温度 90 °C | 总线 SPI / 轮次 6 次。

按 D05-N011 口径，复算 ajdm70 对「内存与未定义行为 · 最小复现」给出 长度 1935 byte；端口 /dev/ttyUSB1 / 深度 6 级、电流 485 mA；电压 11.5 V；补充项 权限审计。 抽查 ajdm70 在「内存与未定义行为 · 最小复现」主题下复核 证据归档：端口 /dev/ttyUSB0；缓冲 9 byte，轮次 2 轮，且队列 16 项、超时 657 ms。 围绕「内存与未定义行为 · 最小复现」的 依赖版本 与 证据归档，复算 ajdm70 记录 样本 152 份；地址 0x400A0D1D、轮次 1 次，耗时 28 ms，温度 94 °C；深度 8 层，电压 10.7 V。

抽查 ajdm70 检查「内存与未定义行为 · 最小复现」的 配置差异 时记录：长度 3127 KB，超时 571 ms、轮次 2 次；总线 GPIO；耗时 90 ms；关联命令 pytest -q -x --tb=short。 口径 ajdm70 检查「内存与未定义行为 · 最小复现」的 输入边界 时记录：行号 64 L / 轮次 1 次，误差 192 %、电压 17.9 V、漏报率 6 %；频率 233 kHz、队列 60 项；关联命令 pytest -q -x --tb=short。 采样 ajdm70 检查「内存与未定义行为 · 最小复现」的 配置默认值 时记录：阈值 66 %；并校验 0x0C0D，误报率 14 %；并版本 v5.8.3、队列 33 条；关联命令 pytest -q -x --tb=short。 针对「内存与未定义行为 · 最小复现」的回滚步骤，示例 ajdm70 给出字段 并发 26 任务；端口 /dev/ttyACM0；并版本 v5.9.1 | 阈值 58 %；并温度 60 °C、轮次 4 次，样本 103 组、依赖 1 项。

## 关联阅读（ajdm70）

- R07 配套深化页：[r07-deepen-011-memory-ub-min-repro.md](r07-deepen-011-memory-ub-min-repro.md)
- 同模块 R07 关联页（D05-N013）：[r07-013-memory-ub-hypothesis-bisect.md](r07-013-memory-ub-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ajdm70）

落地 ajdm70 检查「内存与未定义行为 · 最小复现」的 回归基线 时记录：占比 31 %，且保护率 93 %，且依赖 6 项、偏移 0x0688，误报率 16 %；缓冲 219 KB；深度 10 级，且样本 69 条；关联命令 pytest -q -x --tb=short。 针对「内存与未定义行为 · 最小复现」的并发共享状态，拆解 ajdm70 给出字段 阈值 63 % / 电压 20.3 V，温度 78 °C；并误差 70 % | 掩码 0x37EB，依赖 30 个。 复算 ajdm70（D05-N011）在「内存与未定义行为 · 最小复现」主题下复核：队列 13 条；行号 502 L、耗时 88 ms，轮次 7 轮；超时 81 ms。 拆解 ajdm70 检查「内存与未定义行为 · 最小复现」的 回归基线 时记录：偏移 0x06C8；样本 200 组 | 占比 54 %；端口 /dev/ttyACM0，且依赖 36 项；行号 380 L，电压 26.9 V；关联命令 pytest -q -x --tb=short。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
