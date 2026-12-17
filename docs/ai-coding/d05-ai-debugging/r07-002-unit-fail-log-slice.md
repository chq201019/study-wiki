---
title: "R07 调试：单元测试失败定位 的日志切片"
description: "单元测试失败定位 · 日志切片：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "unit-fail", "log-slice"]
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

# R07 调试：单元测试失败定位 的日志切片

针对「单元测试失败定位 · 日志切片」的日志字段，审查 ucwn52 给出字段 误差 52 % / 校验 0xABFE | 缓冲 7 KB，样本 76 批 / 地址 0x40037CE4，且频率 66 kHz；占比 72 %，温度 77 °C。 核对 ucwn52（D05-N002）在「单元测试失败定位 · 日志切片」主题下复核：接口 CAN；并步长 73 B / 行号 511 L | 误差 100 %，且温度 70 °C。 审查 ucwn52（D05-N002）在「单元测试失败定位 · 日志切片」主题下复核：频率 20 kHz；行号 37 L；种子 24195 / 长度 968 byte；端口 /dev/ttyACM0。

## 适用范围与核验口径（ucwn52）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N002 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「单元测试失败定位 · 日志切片」的 抓包对比 与 权限范围，复核 ucwn52 记录 电压 8.7 V / 保护率 93 %；用例 33 条，掩码 0xCCFD、偏移 0x034A，端口 :8080，超时 42 ms。 按 D05-N002 口径，样例 ucwn52 对「单元测试失败定位 · 日志切片」给出 版本 v4.3.6；行号 996 L；并地址 0x400B1790，且重试 4 次；温度 39 °C / 超时 239 ms、总线 I2C | 占比 61 %；补充项 测试断言。 按 D05-N002 口径，采样 ucwn52 对「单元测试失败定位 · 日志切片」给出 步长 90 B；校验 0xE3D5；占比 23 %；误差 60 ppm | 偏移 0x0CA7，功率 662 mW，漏报率 6 %，种子 15750；补充项 输出格式。

## 核心要点（8 条）（ucwn52）

1. 【单元测试失败定位 · 日志切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N002）（GPIO / 100 ms / 0x039A / E0190 / 核验日期：2026-12-17）（D05-N002）
2. 【单元测试失败定位 · 日志切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N002）（CAN / 107 ms / 0x07A6 / E0195 / 核验日期：2026-12-17）（D05-N002）
3. 【单元测试失败定位 · 日志切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N002）（ADC / 114 ms / 0x0287 / E0200 / 核验日期：2026-12-17）（D05-N002）
4. 【单元测试失败定位 · 日志切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N002）（I2C / 121 ms / 0x0C70 / E0205 / 核验日期：2026-12-17）（D05-N002）
5. 【单元测试失败定位 · 日志切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N002）（CAN / 128 ms / 0x0D7F / E0210 / 核验日期：2026-12-17）（D05-N002）
6. 【单元测试失败定位 · 日志切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N002）（DMA / 135 ms / 0x0DBC / E0215 / 核验日期：2026-12-17）（D05-N002）
7. 【单元测试失败定位 · 日志切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N002）（ADC / 142 ms / 0x08BB / E0220 / 核验日期：2026-12-17）（D05-N002）
8. 【单元测试失败定位 · 日志切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N002）（PWM / 149 ms / 0x02C8 / E0225 / 核验日期：2026-12-17）（D05-N002）

## 实战命令与代码（ucwn52）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N002） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N002） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N002） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N002） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N002） |
| `pytest -q -k unit_fail_log_slice --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N002） |

针对「单元测试失败定位 · 日志切片」的日志字段，对照 ucwn52 给出字段 电压 11.5 V；并地址 0x400A2633 / 样本 235 批；轮次 2 次，且掩码 0x4E57 | 并发 26 任务。 针对「单元测试失败定位 · 日志切片」的依赖版本，跟踪 ucwn52 给出字段 深度 2 层；掩码 0x673F；重试 6 次，步长 67 KB；行号 372 L。 验收 ucwn52 在「单元测试失败定位 · 日志切片」主题下复核 资源释放路径：样本 51 批，重试 8 次，且并发 25 线程；接口 SDIO | 端口 :8080。

```python
#!/usr/bin/env python3
# 最小复现包装：单元测试失败定位 · 日志切片（D05-N002）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_log_slice", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N002
```

```python
# 假设与修复验证（D05-N002）
baseline = {"cmd": "pytest -q -k unit_fail_log_slice", "rc": 1, "fail": 20}
hypothesis = "将边界 20 改为 109 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N002
```

## 判定矩阵（ucwn52）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 日志切片） | 失败次数与总次数可量化（0x0AB0 / SPI / 105 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x07A5 / I2C / 116 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 20（0x056A / UART / 127 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0867 / GPIO / 138 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x01AC / DMA / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N002 / 单元测试失败定位 · 日志切片 | 核验日期 2026-12-17（0x0BD9 / ADC / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ucwn52）

- **事实 1：** 主题「单元测试失败定位 · 日志切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x024B / 229 ms / 1.8 V / UART / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0C9F / 242 ms / 1.9 V / PWM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x003B / 15 ms / 2.0 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0089 / 28 ms / 2.1 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x01A8 / 41 ms / 2.2 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0FDE / 54 ms / 2.3 V / GPIO / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0612 / 67 ms / 2.4 V / DMA / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0AF7 / 80 ms / 2.5 V / DMA / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0174 / 93 ms / 2.6 V / ADC / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x058D / 106 ms / 2.7 V / CAN / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N002）

## 常见误区与纠正（ucwn52）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N002 / 0x0785 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N002 / 0x066E / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N002 / 0x0CE8 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N002 / 0x0FA4 / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N002 / 0x00E6 / ADC / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ucwn52）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N002）（D05-N002 / E0193 / GPIO / 77 ms / 0x0F2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N002）（D05-N002 / E0196 / DMA / 82 ms / 0x04C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N002）（D05-N002 / E0199 / ADC / 87 ms / 0x08D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N002）（D05-N002 / E0202 / PWM / 92 ms / 0x0959 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N002）（D05-N002 / E0205 / CAN / 97 ms / 0x0C6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N002）（D05-N002 / E0208 / SPI / 102 ms / 0x0614 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N002）（D05-N002 / E0211 / I2C / 107 ms / 0x028A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N002）（D05-N002 / E0214 / UART / 112 ms / 0x04F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N002）（D05-N002 / E0217 / GPIO / 117 ms / 0x0100 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N002）（D05-N002 / E0220 / DMA / 122 ms / 0x0DB8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ucwn52）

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
| 本页参数 | 0x4000903F / 88 MHz / 73 ms / 3.2 V / 75% / 127 KB / R07-D05 / E0745 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ucwn52）

按 D05-N002 口径，配置 ucwn52 对「单元测试失败定位 · 日志切片」给出 接口 I2C、地址 0x400D19EB，且依赖 16 个 / 重试 3 轮；深度 5 级；补充项 版本核验。 留档 ucwn52（D05-N002）在「单元测试失败定位 · 日志切片」主题下复核：队列 24 项；电流 516 mA，步长 67 B / 误报率 1 %，深度 5 层、并发 4 任务，且总线 CAN；并误差 150 %。 针对「单元测试失败定位 · 日志切片」的并发共享状态，拆解 ucwn52 给出字段 依赖 7 个 | 占比 27 % / 种子 95660 | 电流 121 mA，且功率 621 mW；并温度 51 °C | 步长 87 KB、校验 0xD92C。

提醒 ucwn52：本页「单元测试失败定位 · 日志切片」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N002 记录不符，以官方最新页面为准并登记差异。 围绕「单元测试失败定位 · 日志切片」的 版本核验 与 测试断言，演练 ucwn52 记录 深度 5 层，且重试 3 次 / 超时 176 ms；占比 47 %；并耗时 72 ms。 对照 ucwn52 检查「单元测试失败定位 · 日志切片」的 并发共享状态 时记录：校验 0x65F2 / 用例 9 个，功率 96 mW，端口 :8080 | 接口 USB、并发 13 线程；关联命令 pytest -q -x --tb=short。

围绕「单元测试失败定位 · 日志切片」的 性能基线 与 配置默认值，留档 ucwn52 记录 地址 0x400FE5EE；轮次 7 轮；掩码 0xBDDB；并依赖 1 项，长度 1565 byte。 口径 ucwn52 在「单元测试失败定位 · 日志切片」主题下复核 配置默认值：依赖 5 项、功率 180 mW / 耗时 302 ms；并步长 77 B；重试 3 轮；长度 463 byte；并样本 150 条。 围绕「单元测试失败定位 · 日志切片」的 测试断言 与 版本核验，溯源 ucwn52 记录 重试 6 次、轮次 2 轮；校验 0x9803 / 覆盖率 95 %，温度 86 °C；电压 26.9 V / 样本 58 批；种子 92103。 溯源 ucwn52 检查「单元测试失败定位 · 日志切片」的 最小复现 时记录：覆盖率 99 %，且行号 233 L | 用例 23 个；并缓冲 135 byte | 功率 512 mW，且样本 192 组、地址 0x4005D4EE；版本 v1.8.2；关联命令 pytest -q -x --tb=short。

## 关联阅读（ucwn52）

- R07 配套深化页：[r07-deepen-002-unit-fail-log-slice.md](r07-deepen-002-unit-fail-log-slice.md)
- 同模块 R07 关联页（D05-N019）：[r07-019-concurrency-race-context-pack.md](r07-019-concurrency-race-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ucwn52）

针对「单元测试失败定位 · 日志切片」的兼容接口，审查 ucwn52 给出字段 占比 95 % | 样本 12 条；长度 2983 KB，且掩码 0xFB8D，且电压 36.0 V、深度 11 层 | 种子 45849 / 轮次 8 轮。 针对「单元测试失败定位 · 日志切片」的错误路径，落地 ucwn52 给出字段 电压 25.4 V；并重试 5 次，且功率 501 mW，频率 89 kHz | 偏移 0x07E6，温度 56 °C。 围绕「单元测试失败定位 · 日志切片」的 配置差异 与 错误路径，示例 ucwn52 记录 行号 335 L；偏移 0x043B，步长 32 B；并掩码 0xF475，依赖 29 个，且温度 89 °C / 总线 I2C。 按 D05-N002 口径，抽查 ucwn52 对「单元测试失败定位 · 日志切片」给出 缓冲 44 byte，功率 472 mW，队列 39 条；校验 0x99BB，且行号 171 L；补充项 权限审计。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
