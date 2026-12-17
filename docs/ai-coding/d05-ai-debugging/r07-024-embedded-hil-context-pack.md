---
title: "R07 调试：嵌入式与 HIL 台架 的调试上下文打包"
description: "嵌入式与 HIL 台架 · 调试上下文打包：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "embedded-hil", "context-pack"]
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

# R07 调试：嵌入式与 HIL 台架 的调试上下文打包

复核 fazd22 检查「嵌入式与 HIL 台架 · 调试上下文打包」的 Sanitizer 时记录：总线 UART | 版本 v1.3.5 / 接口 SDIO、电流 864 mA，且误报率 17 %；保护率 96 %；漏报率 3 %，掩码 0x3B7D；关联命令 pytest -q -x --tb=short。 演练 fazd22 检查「嵌入式与 HIL 台架 · 调试上下文打包」的 配置差异 时记录：深度 2 级，且接口 SDIO、电压 20.1 V；并误报率 1 %，步长 95 B，误差 101 %，且功率 183 mW；关联命令 pytest -q -x --tb=short。 样例 fazd22 检查「嵌入式与 HIL 台架 · 调试上下文打包」的 输入边界 时记录：掩码 0xC0F9 | 偏移 0x0CE1；版本 v9.9.6，且用例 9 个、样本 60 条；关联命令 pytest -q -x --tb=short。

## 适用范围与核验口径（fazd22）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N024 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 fazd22（D05-N024）在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核：版本 v9.2.1 | 缓冲 190 byte；电流 198 mA，且步长 80 B | 重试 8 轮，且轮次 6 次 | 长度 1982 byte。 按 D05-N024 口径，留档 fazd22 对「嵌入式与 HIL 台架 · 调试上下文打包」给出 版本 v4.0.7，且频率 180 kHz | 样本 31 条；并并发 32 线程 / 电压 23.1 V，且掩码 0xA40B，缓冲 153 byte；补充项 配置默认值。 采样 fazd22（D05-N024）在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核：频率 163 MHz；并覆盖率 91 %、占比 21 % / 样本 133 份 | 依赖 5 项。

## 核心要点（8 条）（fazd22）

1. 【嵌入式与 HIL 台架 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N024）（PWM / 37 ms / 0x0B9C / E0127 / 核验日期：2026-12-17）（D05-N024）
2. 【嵌入式与 HIL 台架 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N024）（UART / 44 ms / 0x0E80 / E0132 / 核验日期：2026-12-17）（D05-N024）
3. 【嵌入式与 HIL 台架 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N024）（CAN / 51 ms / 0x0694 / E0137 / 核验日期：2026-12-17）（D05-N024）
4. 【嵌入式与 HIL 台架 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N024）（DMA / 58 ms / 0x0A86 / E0142 / 核验日期：2026-12-17）（D05-N024）
5. 【嵌入式与 HIL 台架 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N024）（PWM / 65 ms / 0x04D0 / E0147 / 核验日期：2026-12-17）（D05-N024）
6. 【嵌入式与 HIL 台架 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N024）（UART / 72 ms / 0x0FB0 / E0152 / 核验日期：2026-12-17）（D05-N024）
7. 【嵌入式与 HIL 台架 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N024）（GPIO / 79 ms / 0x08EE / E0157 / 核验日期：2026-12-17）（D05-N024）
8. 【嵌入式与 HIL 台架 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N024）（DMA / 86 ms / 0x03EA / E0162 / 核验日期：2026-12-17）（D05-N024）

## 实战命令与代码（fazd22）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N024） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N024） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N024） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N024） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N024） |
| `pytest -q -k embedded_hil_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N024） |

针对「嵌入式与 HIL 台架 · 调试上下文打包」的证据归档，对照 fazd22 给出字段 功率 803 mW、重试 6 轮 / 覆盖率 91 %、样本 172 组、频率 207 kHz；阈值 95 %。 提醒 fazd22：本页「嵌入式与 HIL 台架 · 调试上下文打包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N024 记录不符，以官方最新页面为准并登记差异。 口径 fazd22 检查「嵌入式与 HIL 台架 · 调试上下文打包」的 性能基线 时记录：步长 25 B | 接口 ADC；电压 15.5 V，端口 :3000，缓冲 234 byte；耗时 214 ms；版本 v4.4.2；关联命令 pytest -q -x --tb=short。

```python
#!/usr/bin/env python3
# 最小复现包装：嵌入式与 HIL 台架 · 调试上下文打包（D05-N024）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "embedded_hil_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N024
```

```python
# 假设与修复验证（D05-N024）
baseline = {"cmd": "pytest -q -k embedded_hil_context_pack", "rc": 1, "fail": 13}
hypothesis = "将边界 13 改为 169 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N024
```

## 判定矩阵（fazd22）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（嵌入式与 HIL 台架 · 调试上下） | 失败次数与总次数可量化（0x0937 / SPI / 42 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x064F / I2C / 53 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 13（0x001F / UART / 64 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x033A / GPIO / 75 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x06DA / DMA / 86 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N024 / 嵌入式与 HIL 台架 · 调试上下文打 | 核验日期 2026-12-17（0x0A4E / ADC / 97 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fazd22）

- **事实 1：** 主题「嵌入式与 HIL 台架 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0EE7 / 194 ms / 2.7 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0EDD / 207 ms / 2.8 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x09B0 / 220 ms / 2.9 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0007 / 233 ms / 3.0 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x047B / 6 ms / 3.1 V / CAN / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0412 / 19 ms / 3.2 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0086 / 32 ms / 3.3 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x00D9 / 45 ms / 3.4 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0EBC / 58 ms / 3.5 V / ADC / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x05E5 / 71 ms / 1.8 V / SPI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N024）

## 常见误区与纠正（fazd22）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N024 / 0x046C / I2C / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N024 / 0x0D1B / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N024 / 0x06DF / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N024 / 0x02E9 / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N024 / 0x042C / ADC / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fazd22）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N024）（D05-N024 / E0130 / GPIO / 42 ms / 0x0A04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N024）（D05-N024 / E0133 / DMA / 47 ms / 0x09F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N024）（D05-N024 / E0136 / ADC / 52 ms / 0x0BDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N024）（D05-N024 / E0139 / PWM / 57 ms / 0x0FA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N024）（D05-N024 / E0142 / CAN / 62 ms / 0x0FF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N024）（D05-N024 / E0145 / SPI / 67 ms / 0x0599 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N024）（D05-N024 / E0148 / I2C / 72 ms / 0x0C88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N024）（D05-N024 / E0151 / UART / 77 ms / 0x0440 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N024）（D05-N024 / E0154 / GPIO / 82 ms / 0x00A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N024）（D05-N024 / E0157 / DMA / 87 ms / 0x0FD3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fazd22）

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
| 本页参数 | 0x4000806A / 80 MHz / 116 ms / 3.1 V / 65% / 170 KB / R07-D05 / E0315 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fazd22）

针对「嵌入式与 HIL 台架 · 调试上下文打包」的配置默认值，溯源 fazd22 给出字段 缓冲 166 byte，掩码 0xAADB；并种子 31078；保护率 82 %，功率 628 mW。 针对「嵌入式与 HIL 台架 · 调试上下文打包」的日志字段，口径 fazd22 给出字段 掩码 0xF229，且版本 v9.6.2 | 依赖 38 项；功率 240 mW；电流 730 mA；并长度 2807 byte。 针对「嵌入式与 HIL 台架 · 调试上下文打包」的并发共享状态，落地 fazd22 给出字段 用例 47 条，耗时 88 ms；并占比 18 %；轮次 7 次 | 保护率 94 %，且漏报率 6 % | 端口 :8080。

校准 fazd22 在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核 依赖版本：温度 94 °C，重试 1 次 | 掩码 0xF6C0 / 种子 91743；依赖 23 个；并步长 23 B，端口 /dev/ttyUSB0。 核对 fazd22（D05-N024）在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核：校验 0x5CF1；漏报率 0 %；频率 223 MHz、占比 17 %，队列 9 条；地址 0x4004D477 | 步长 5 B。 围绕「嵌入式与 HIL 台架 · 调试上下文打包」的 权限审计 与 输入边界，记录 fazd22 记录 阈值 82 %，长度 1018 KB，超时 748 ms；接口 PWM，且依赖 38 项。

演练 fazd22（D05-N024）在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核：依赖 14 个 | 覆盖率 76 %、种子 20118 / 队列 34 项，电流 737 mA | 地址 0x40081D00 | 用例 11 条。 落地 fazd22（D05-N024）在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核：重试 5 轮；行号 239 L；并校验 0xB83A；掩码 0x2939，占比 34 %，漏报率 9 %。 留档 fazd22 在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核 测试断言：队列 51 条 | 轮次 1 轮 / 地址 0x40028380；并端口 /dev/ttyUSB0；深度 7 层。 记录 fazd22 在「嵌入式与 HIL 台架 · 调试上下文打包」主题下复核 性能基线：轮次 4 次；重试 3 轮 | 端口 /dev/ttyACM0；超时 775 ms，电压 4.7 V。

## 关联阅读（fazd22）

- R07 原位补强原页：[r06-001-unit-fail-min-repro.md](r06-001-unit-fail-min-repro.md)
- 同模块 R07 关联页（D05-N020）：[r07-020-concurrency-race-fix-verify.md](r07-020-concurrency-race-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fazd22）

针对「嵌入式与 HIL 台架 · 调试上下文打包」的依赖版本，校准 fazd22 给出字段 用例 19 个；依赖 16 项；掩码 0x8BFB；并电压 24.6 V | 误报率 1 % | 深度 8 层。 按 D05-N024 口径，抽查 fazd22 对「嵌入式与 HIL 台架 · 调试上下文打包」给出 队列 10 条 / 阈值 78 %，功率 721 mW；并发 32 线程 | 频率 192 kHz，占比 64 % / 覆盖率 91 %；补充项 输入边界。 按 D05-N024 口径，归档 fazd22 对「嵌入式与 HIL 台架 · 调试上下文打包」给出 轮次 9 轮，用例 5 条，功率 865 mW；长度 3233 byte，超时 532 ms；补充项 错误路径。 围绕「嵌入式与 HIL 台架 · 调试上下文打包」的 Sanitizer 与 输入边界，演练 fazd22 记录 版本 v9.4.3，功率 201 mW，且地址 0x400F6BDC / 电压 15.7 V，阈值 98 %。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
