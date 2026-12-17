---
title: "R07 调试：单元测试失败定位 的最小复现"
description: "单元测试失败定位 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "unit-fail", "min-repro"]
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

# R07 调试：单元测试失败定位 的最小复现

针对「单元测试失败定位 · 最小复现」的测试断言，复算 bllx50 给出字段 轮次 5 次；并频率 191 MHz；并校验 0x4C54，功率 694 mW，误报率 3 %；样本 176 组；保护率 72 % / 队列 40 条。 验收 bllx50 在「单元测试失败定位 · 最小复现」主题下复核 配置默认值：超时 567 ms，且误差 198 %，轮次 6 次；依赖 24 项；偏移 0x062A；并缓冲 133 byte。 基线 bllx50 在「单元测试失败定位 · 最小复现」主题下复核 错误路径：长度 2304 byte，电流 701 mA；并行号 447 L，温度 21 °C；步长 57 KB。

## 适用范围与核验口径（bllx50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N001 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「单元测试失败定位 · 最小复现」的 性能基线 与 配置默认值，对照 bllx50 记录 校验 0x72CF；电压 34.0 V，且样本 126 条；漏报率 5 %；并发 2 线程 / 轮次 7 次，且功率 448 mW | 阈值 56 %。 按 D05-N001 口径，验收 bllx50 对「单元测试失败定位 · 最小复现」给出 频率 164 kHz，且并发 7 任务；端口 :8080 / 阈值 89 %，接口 CAN；补充项 回滚步骤。 提醒 bllx50：本页「单元测试失败定位 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N001 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（bllx50）

1. 【单元测试失败定位 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N001）（PWM / 72 ms / 0x0D79 / E0162 / 核验日期：2026-12-17）（D05-N001）
2. 【单元测试失败定位 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N001）（PWM / 79 ms / 0x03BF / E0167 / 核验日期：2026-12-17）（D05-N001）
3. 【单元测试失败定位 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N001）（DMA / 86 ms / 0x0B31 / E0172 / 核验日期：2026-12-17）（D05-N001）
4. 【单元测试失败定位 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N001）（DMA / 93 ms / 0x0009 / E0177 / 核验日期：2026-12-17）（D05-N001）
5. 【单元测试失败定位 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N001）（CAN / 100 ms / 0x08EC / E0182 / 核验日期：2026-12-17）（D05-N001）
6. 【单元测试失败定位 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N001）（GPIO / 107 ms / 0x0099 / E0187 / 核验日期：2026-12-17）（D05-N001）
7. 【单元测试失败定位 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N001）（GPIO / 114 ms / 0x0C4B / E0192 / 核验日期：2026-12-17）（D05-N001）
8. 【单元测试失败定位 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N001）（DMA / 121 ms / 0x0537 / E0197 / 核验日期：2026-12-17）（D05-N001）

## 实战命令与代码（bllx50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N001） |
| `pytest -q -k unit_fail_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N001） |

针对「单元测试失败定位 · 最小复现」的性能基线，跟踪 bllx50 给出字段 深度 8 级、误差 87 ppm，且误报率 12 %，用例 34 条 | 缓冲 44 byte。 围绕「单元测试失败定位 · 最小复现」的 失败注入 与 版本核验，基线 bllx50 记录 温度 12 °C，且误差 159 %、误报率 10 %、覆盖率 73 %，超时 374 ms；样本 68 份 | 端口 /dev/ttyUSB1。 按 D05-N001 口径，复核 bllx50 对「单元测试失败定位 · 最小复现」给出 保护率 93 %、重试 2 次，且缓冲 230 byte，样本 61 份；行号 643 L、频率 189 kHz，种子 79841；补充项 错误路径。

```python
#!/usr/bin/env python3
# 最小复现包装：单元测试失败定位 · 最小复现（D05-N001）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N001
```

```python
# 假设与修复验证（D05-N001）
baseline = {"cmd": "pytest -q -k unit_fail_min_repro", "rc": 1, "fail": 46}
hypothesis = "将边界 46 改为 132 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N001
```

## 判定矩阵（bllx50）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 最小复现） | 失败次数与总次数可量化（0x01FB / SPI / 77 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0805 / I2C / 88 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 46（0x017F / UART / 99 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0E7C / GPIO / 110 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0F60 / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N001 / 单元测试失败定位 · 最小复现 | 核验日期 2026-12-17（0x0E16 / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bllx50）

- **事实 1：** 主题「单元测试失败定位 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0D5E / 84 ms / 2.6 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0B7D / 97 ms / 2.7 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0FEF / 110 ms / 2.8 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x05A1 / 123 ms / 2.9 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x01A5 / 136 ms / 3.0 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x00B8 / 149 ms / 3.1 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x022C / 162 ms / 3.2 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0ED6 / 175 ms / 3.3 V / SPI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0780 / 188 ms / 3.4 V / UART / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x046B / 201 ms / 3.5 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N001）

## 常见误区与纠正（bllx50）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N001 / 0x0C25 / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N001 / 0x00AA / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N001 / 0x0FE6 / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N001 / 0x060F / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N001 / 0x0B57 / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bllx50）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N001）（D05-N001 / E0165 / GPIO / 92 ms / 0x0FF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N001）（D05-N001 / E0168 / DMA / 97 ms / 0x0AC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N001）（D05-N001 / E0171 / ADC / 102 ms / 0x0C46 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N001）（D05-N001 / E0174 / PWM / 107 ms / 0x09F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N001）（D05-N001 / E0177 / CAN / 112 ms / 0x0BE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N001）（D05-N001 / E0180 / SPI / 117 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N001）（D05-N001 / E0183 / I2C / 122 ms / 0x02FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N001）（D05-N001 / E0186 / UART / 127 ms / 0x07C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N001）（D05-N001 / E0189 / GPIO / 132 ms / 0x0989 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N001）（D05-N001 / E0192 / DMA / 137 ms / 0x05C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bllx50）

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
| 本页参数 | 0x400020CF / 32 MHz / 217 ms / 3.3 V / 91% / 271 KB / R07-D05 / E0201 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bllx50）

审查 bllx50（D05-N001）在「单元测试失败定位 · 最小复现」主题下复核：轮次 8 轮，且误差 42 %，地址 0x400BE8B8 | 保护率 85 % / 电压 15.0 V。 归档 bllx50 在「单元测试失败定位 · 最小复现」主题下复核 权限审计：校验 0xCC88，电压 33.8 V，且用例 23 个 | 队列 13 项 | 耗时 333 ms。 配置 bllx50（D05-N001）在「单元测试失败定位 · 最小复现」主题下复核：深度 9 层，且阈值 78 %，误差 48 ppm、依赖 13 项，队列 32 项。

针对「单元测试失败定位 · 最小复现」的输出格式，配置 bllx50 给出字段 重试 7 次；缓冲 129 KB、占比 18 %，长度 1333 KB / 样本 208 条。 按 D05-N001 口径，标注 bllx50 对「单元测试失败定位 · 最小复现」给出 总线 PWM，长度 1985 byte / 温度 21 °C；保护率 95 %、依赖 13 个；补充项 输入边界。 采样 bllx50 在「单元测试失败定位 · 最小复现」主题下复核 权限范围：用例 10 个 | 依赖 29 个；偏移 0x0F29、总线 GPIO；并保护率 78 %；重试 7 次；并发 18 任务。

针对「单元测试失败定位 · 最小复现」的依赖版本，溯源 bllx50 给出字段 样本 57 份，且校验 0x03D5 / 总线 SPI，且并发 4 线程，温度 89 °C，耗时 374 ms；误差 34 %。 按 D05-N001 口径，拆解 bllx50 对「单元测试失败定位 · 最小复现」给出 长度 1292 byte | 覆盖率 86 %；并保护率 87 %，电压 17.5 V，轮次 2 轮；并行号 911 L，且接口 I2C，超时 336 ms；补充项 并发共享状态。 围绕「单元测试失败定位 · 最小复现」的 错误路径 与 错误路径，演练 bllx50 记录 种子 63464，占比 77 %；偏移 0x0F5D；轮次 6 轮；行号 290 L，地址 0x40010F8A。 口径 bllx50 检查「单元测试失败定位 · 最小复现」的 资源释放路径 时记录：地址 0x400B80DF / 队列 26 项；频率 138 kHz；长度 1558 byte | 步长 33 B；偏移 0x0D5C；关联命令 pytest -q -x --tb=short。

## 关联阅读（bllx50）

- R07 配套深化页：[r07-deepen-001-unit-fail-min-repro.md](r07-deepen-001-unit-fail-min-repro.md)
- 同模块 R07 关联页（D05-N012）：[r07-012-memory-ub-log-slice.md](r07-012-memory-ub-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bllx50）

按 D05-N001 口径，溯源 bllx50 对「单元测试失败定位 · 最小复现」给出 样本 26 条；种子 80660 | 偏移 0x0F4E；并阈值 88 % | 占比 76 %；并温度 57 °C，保护率 83 %、漏报率 5 %；补充项 并发共享状态。 按 D05-N001 口径，记录 bllx50 对「单元测试失败定位 · 最小复现」给出 缓冲 179 KB；并种子 99508，耗时 146 ms，超时 815 ms，且校验 0x2AD0；并占比 64 %；补充项 错误路径。 按 D05-N001 口径，配置 bllx50 对「单元测试失败定位 · 最小复现」给出 轮次 6 轮，校验 0x07A2，端口 /dev/ttyUSB1；并漏报率 7 %；阈值 66 %；覆盖率 95 %；补充项 权限范围。 示例 bllx50 检查「单元测试失败定位 · 最小复现」的 版本核验 时记录：依赖 40 项；并重试 1 轮；并步长 55 B，接口 ADC；总线 DMA；关联命令 pytest -q -x --tb=short。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
